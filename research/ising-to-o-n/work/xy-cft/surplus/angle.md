# 固定底图上的角斜率和实际贯穿

**有限图推导，待复核。** 取连通铁磁单位圆图，第一轴纵场 $h\ge0$ 非零。场可拆成带标号的任意多组，记组为 $u,v,\ldots$，用同一字母表示各组的非负强度向量。角扰动时每组单独转动，包括同点的不同组。$X_i=\cos\theta_i,\ Y_i=\sin\theta_i$。在普通点 $i$ 置
$$
  U_i=\langle\cos 2\theta_i\rangle_h,\quad
  P_i(f)=\langle\sin2\theta_i\,Y_f\rangle_h,\quad
  C_i(f,g)=\operatorname{Cov}_h(Y_i^2,Y_fY_g).
$$
$f,g$ 为组强度的任意实线性组合。按[双份开迹](../amplitude/share.md)记无向总重数和场端标号为 $n$，和角 $\alpha$、差角 $\delta$ 的两层在给定 $n$ 时独立同律。选差层，开迹 $\gamma$ 的份额为 $R_{\gamma,i}$，置
$$
  R_i=\sum_\gamma R_{\gamma,i},\quad
  r_i=E[R_i\mid n],\qquad
  A_i(u)=\frac12 E\left[\sum_\gamma R_{\gamma,i}
                      \#(\partial\gamma\cap u)\,\middle|\,n\right] .
$$
$\partial\gamma$ 指两枚场端标号，$A_i(f)$ 线性延拓，故 $A_i(h)=r_i$。记 $f_u,g_u$ 为各组的系数，$d(f,g)=\sum_u f_u g_u u$，定义
$$
  H_i(f,g)=\tfrac12\partial_{d(f,g)}U_i .
$$
导数沿实际强度方向。此对角项依赖分组。由 Ginibre 作用于增广一枚自由场点的图，$H_i\succeq0$。

## 单份贯穿损失的矩阵下界

实色单份横路用 $\mu_{fg,h}$，$p$ 为最终余振幅。记
$$
 B_i(f,g)=\frac12\int(1-p_i^2)\,d\mu_{fg,h},\qquad
 D_i(f,g)=\frac12\int(U_i-U_i^p)\,d\mu_{fg,h},\qquad
 U_i^p=p_i^2\langle\cos 2\theta_i\rangle_{p,h}.
$$
最后一项明确计入外腿振幅，和[未乘外腿的背景](../../large-charge/defect.md)略有区别。$D_i$ 的被积量由 Ginibre 非负。对任意实权用双线性延拓。置 $\widehat C_i=C_i+H_i$，$\widehat D_i=D_i+H_i$。则
$$
 \boxed{\quad
  \widehat C_i(f,g)=2E[A_i(f)A_i(g)]=B_i(f,g)+\widehat D_i(f,g).
 \quad}                                                           \tag{1}
$$
特别 $\widehat C_i$ 在各组上的矩阵是非负向量外积的均值。在组系数空间有半正定次序
$$
 \boxed{\qquad \widehat D_i\succeq\frac{\widehat C_i}{2}
      \succeq \frac{P_i^{\mathsf T}P_i}{4U_i}\succeq B_i .
 \qquad}                                                          \tag{2}
$$
等价地，对任何一组带号端 $f$，
$$
 \widehat D_i(f,f)-B_i(f,f)=
     2E\left[A_i(f)-\frac{P_i(f)}{2U_i}r_i\right]^2
       +2\left[\frac{P_i(f)^2}{4U_i}-B_i(f,f)\right].
                                                                    \tag{3}
$$
其中两项分别非负。$f=h$ 时各差为零。如果恰好只有 $u,v$ 两组，则
$$
 \frac{P_i(u)P_i(v)}{4U_i}\le B_i(u,v)
       \le C_i(u,v)\le\frac{P_i(u)P_i(v)}{2U_i},\qquad
 \int(U_i-U_i^p)\,d\mu_{uv,h}\le 2 B_i(u,v).
                                                                    \tag{4}
$$
这里最后一式的右侧正是同一贯穿在 $i$ 的平均实际时间，未除以总质量。两组不覆盖全场时不能直接使用 (4)。

为证 (1)，将两份物理角写成 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$。给和层各组场端加角 $t f$，差层各组加角 $s g$，此处角速度用 $f,g$ 在组上的系数。每枚强度 $u_j$ 的场端因子为
$$
       2u_j\cos(\alpha_j-t f_u)\cos(\delta_j-s g_u).
$$
在一层插入 $\sin2\delta_i$，拆开一处配对段。落在闭圈上收缩为零，落在开迹上把两端方向的余弦差换成正弦和，即以 $\sin(s(g_a+g_b))$ 代替 $\cos(s(g_a-g_b))$，$a,b$ 是两端组。按[一枚两腿标记](../amplitude/share.md#两端贯穿的局部读数)的同一权比，给定 $n$ 后的未归一一阶系数为 $2A_i(g)$ 乘零角的条件配分。于是
$$
 \left.\partial_t\partial_s
 \langle\sin2\alpha_i\sin2\delta_i\rangle\right|_0
       =4E[A_i(f)A_i(g)] .
$$
物理两份分别转过 $t f+s g,\ t f-s g$，且插入是 $(\cos2\theta'_i-\cos2\theta_i)/2$。混合导数给
$$
     -\operatorname{Cov}(\cos2\theta_i,Y_fY_g)+\partial_{d(f,g)}U_i
                =2\widehat C_i(f,g).
$$
第二项来自同一组角度的二阶导，不能将同组两次微分换作拆组后只读不同标号。另一方面按[四点的两种配偶](../../large-charge/defect.md#三个精确读数)先抽真实的 $f,g$ 横路，直配以外部分是 $2B_i(f,g)$，在直配中余图的实际横向对角为 $(p_i^2-U_i^p)/2$。扣掉未删前对角得 $D_i(f,g)-B_i(f,g)$，合并即证 (1)。

一层插入 $\sin2\delta_i$，另一层插入 $\cos2\alpha_i$，只取差层的一阶。由 $\sin2\delta_i\cos2\alpha_i=(\sin2\theta_i-\sin2\theta'_i)/2$ 得
$$
                 2 E A_i(f)r_i=P_i(f),\qquad E r_i^2=U_i .
$$
第二式可用 $f=h$ 和整体旋转。故 (2) 的中间比较是 Cauchy。又由[两条指定腿的矩阵上界](../arm/pairing.md#一枚访问点)，$B_i$ 至多一个正特征值且 $B_i(h,h)=U_i,\ 2B_i(f,h)=P_i(f)$，后两式见[实际场端](../../large-charge/defect.md#两个指定配对终点)。将 $f$ 减去 $P_i(f)h/(2U_i)$，所得方向与 $h$ 关于 $B_i$ 正交，故二次量非正。这给 (2) 的最后一项，结合 (1) 即得第一项与 (3)。

当 $h=u+v$ 时，$H_i(u,v)=0$。在 (2) 中相邻两项之差都以全一向量为核，因此各自非对角元非正。反读 (2) 中间和右边即给 (4)，$B_i(u,v)\le C_i(u,v)$ 直接由 $D_i$ 的逐路非负。具体地有
$$
 \boxed{\quad
    2B_i(u,v)-\int(U_i-U_i^p)\,d\mu_{uv,h}
     =4\left[B_i(u,v)-\frac{P_i(u)P_i(v)}{4U_i}\right]
       +4 E\left[A_i(u)-\frac{P_i(u)}{2U_i}r_i\right]^2 .
 \quad}                                                             \tag{5}
$$
两个非负项分别来自单份实际配偶、双份底图上的角响应涨落。

## 双份底图上的贯穿交点

仍取 $h=u+v$。在差层令 $c_\gamma$ 指示 $\gamma$ 两端分属这两组，$N=\sum_\gamma c_\gamma$。记
$$
 J_{\gamma,i}=R_{\gamma,i}(R_i-R_{\gamma,i}),\quad
 S_i=\sum_\gamma J_{\gamma,i},\quad
 D_i^\times=\sum_\gamma c_\gamma J_{\gamma,i},
        \qquad \mathcal T=K_h(u,v).
$$
在[一枚标记的贯穿公式 (5)](../amplitude/share.md#两端贯穿的局部读数)基础上，两条不同开迹的真实交点有
$$
 \boxed{\qquad P_i(u)P_i(v)=
         2 E D_i^\times-\tfrac14 E\operatorname{Cov}(S_i,N\mid n).
 \qquad}                                                         \tag{6}
$$
因此对于任意非负观测权 $w_i$，
$$
 \left|\sum_i w_i\big[P_i(u)P_i(v)-2E D_i^\times\big]\right|
       \le \frac14\left[\frac43\mathcal T\,
                  E\operatorname{Var}\left(\sum_i w_i S_i\mid n\right)
                       \right]^{1/2}.                              \tag{7}
$$
由[交点平方估计 (3)](../conductance/square.md#有限图)右端的条件方差可按 $\sin2\theta$ 的相关平方和及近处 $S$ 的二次矩计费。

给差层 $u$ 组角 $t$ 时，两份物理图在该组的角为 $t,-t$。改在和层转动则物理角为 $t,t$。令 $Z(t)$ 为一份物理图在该组转角 $t$ 后的**归一化**二荷矩 $\langle z_i^2\rangle_t$，故 $Z(0)=U_i,\ Z'(0)=\mathrm i P_i(u)$。两次实验都读 $\cos4\delta_i$。差层转角给 $\Re Z(t)^2$，此处指先平方再取实部。和层转角给 $|Z(t)|^2$。第二种减去第一种的二阶导数恰为 $4P_i(u)^2$。

在差层按[一枚四腿标记](../conductance/contact.md#二次谐波的场强导数)拆两条不同开迹 $\gamma,\eta$，写 $k$ 为两条迹共四个末端中在 $u$ 的个数。差层转角时，归一化分母为 $E(\cos t)^N$，分子为
$$
   E\sum_{\gamma\ne\eta}
      R_{\gamma,i}R_{\eta,i}\,\cos(kt)
                         (\cos t)^{N-c_\gamma-c_\eta}.
$$
确实，四枚同号标腿到达场端时相位相乘，故被拆两条的端角全部相加。和层转角则分母不变，分子为 $E[S_i E((\cos t)^N\mid n)]$。只读二阶导得
$$
 4P_i(u)^2=E\operatorname{Cov}(S_i,N\mid n)+
       E\sum_{\gamma\ne\eta} R_{\gamma,i}R_{\eta,i}
                                     (k^2-c_\gamma-c_\eta).
$$
若改读复的 $e^{4\mathrm i\delta_i}$，差层转角的一阶导数给
$E\sum_{\gamma\ne\eta}R_{\gamma,i}R_{\eta,i} k=2U_iP_i(u)$。
固定四条支路，三种补配等权，其中跨组线对条数的平均为 $k(4-k)/3$，见[标号补配](../conductance/contact.md#交点上的两次配对)。故上式末项为 $8U_iP_i(u)-8E D_i^\times$。由 $P_i(u)+P_i(v)=2U_i$ 得 (6)。最后 $E\operatorname{Var}(N\mid n)\le4\mathcal T/3$，见[净荷的四阶量](../amplitude/share.md#净荷的四阶量)，Cauchy 即得 (7)。

(6) 的条件协方差没有逐点符号假设。在无界曲率纪录 $\mathcal T$ 上，为了把大部分角斜率乘积落到实际贯穿交点，还需将 (7) 的右端压至比左侧比较单位小的量级。
