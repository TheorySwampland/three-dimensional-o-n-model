# 穿点实磁源只多一个幂次

**研究推导，待复核。** 取[实磁源和涡线相位](esscher.md#任意源下的位置平均)的同一记号。先在齐次有界质量段，固定层取热力学极限。用 $q$ 表 $k$ 枚平衡的单位荷，$a=k\Delta_1$，假设
$$
                                  a<1/2 .
$$
因此可取二点或四点。设点互距至少 $h$，$\epsilon\le h\le1$。不用任何时间次序或空板，源可任意穿荷。令
$$
     Y_q=\mathfrak f-U_q,\qquad
     F_q(v)=\log\mathbb E_q e^{(v,Y_q)}-\tfrac12\|Pv\|^2
                              =\log\frac{W_q(v)}{H_q} .
$$
沿用格步计数的二阶范数。$F_q$ 对扣去确定 Coulomb 的真面定义，未按带荷均值再中心化。

## 结论

任意实平方可和源 $v$ 满足
$$
       \boxed{\qquad
           W_q(v)\le C_k\epsilon^a\big(h^{-1}+\|Pv\|^2\big)^a .
             \qquad}                                               \tag{1}
$$
点在有界紧集内且互距另有固定下界时，得到
$$
        F_q(v)\le C+a\log(1+\|Pv\|^2).
$$
对距离 $h\le1$ 的一对反号单位荷，即使 $h$ 趋零，也有
$$
       \boxed{\qquad
        \mathbb E_q e^{(v,Y_q)}
          \le C(1+h\|Pv\|^2)^{2\Delta_1}e^{\|Pv\|^2/2}.
                \qquad}                                           \tag{2}
$$
同一结论适用于逐站有界的非齐次实质量，所有常数对相应固定质量段一致。对连续模型先按原格 $v_\epsilon=\epsilon^{3/2}v$ 取光滑窗，再由[穿点二阶连续性](../guard/compensate.md#记号和结论)延到 $L^2$。此时 $\mathfrak f$ 为 $J/c_e$，$c_e=e/(2\pi)$，$U_q=-\nabla G_0 q/c_e$，$G_0(x)=1/(4\pi |x|)$，$P$ 为连续横向投影。$Y_q$ 可在 $L^2$ 上读取，未分别对两个奇异项断言这一点。

## 两个平移模量

用[无荷涡线律 (4)](esscher.md#任意源下的位置平均)，沿任一坐标轴同时平移点和源，物理位移为 $x\in\epsilon\mathbb Z$。写
$$
                  Z_x=Z(\tau_x q),\qquad L_x=L(\tau_x v).
$$
在共同有限环面上有 $\mathbb E_{\rm vor} Z_x L_x=W_q(v)$。下文所有有限组相位的联合矩可先由紧性取聚点再使用，只需共同真实律的配分、相位差和真空二阶矩。

若 $|x-y|\le h/10$，按[保留短路的估计 (6)](esscher.md#任意源下的位置平均)有
$$
    0\le \mathbb E_{\rm vor} Z_x\overline{Z_y}
               \le C_k \epsilon^{2a}(\epsilon+|x-y|)^{-2a}.
$$
所以任意长度 $\delta=m\epsilon\le h/10$ 的连续 $m$ 个平移值，平均的 $L^2$ 范数至多 $C_k(\epsilon/\delta)^a$。这里用 $2a<1$。

另一边，相位 $L(v)$ 的实指数变量，即 $-2\pi\sqrt c(Pv,m_{\rm vor})$，方差为
$$
                A(v)=\|Pv\|^2-\mathbb E_0(v,\mathfrak f)^2,
$$
由[同一 Poisson 变换](../lattice/maxwell.md#定理二分出-coulomb-自能)在零处作二阶导。按[全频极化乘子](../lattice/momentum.md#结论和参数)及
$|e^{i\theta l}-1|^2\le C |l|\,|e^{i\theta}-1|$ 对整数 $l$ 成立，得
$$
 \begin{aligned}
    \|L_x-L_y\|_{L^2}^2
         &\le A(\tau_x v-\tau_y v)
                       \le C |x-y|\|Pv\|^2 .                       \tag{3}
 \end{aligned}
$$
确实格步动量的亏量乘子至多 $Cg_N^2/|\xi(p)|$，$|\xi(p)|^2=\sum_i|e^{ip_i}-1|^2$。代入 $l=(x-y)/\epsilon$，用 $g_N^2=e^2\epsilon$。先取有限支撑源再按二阶范数逼近即可。若不取固定层的矩极限，第一式也可由 $2(1-\mathbb E_{\rm vor} L(\tau_xv-\tau_yv))$ 及真空协方差下界得到。

## 共同平移的二进求和

取 $m=2^j$，$I=\{0,\epsilon,\ldots,(m-1)\epsilon\}$，$\delta=m\epsilon\le h/10$。在 $\operatorname{avg}_{x\in I} Z_x L_x$ 中先把 $L_x$ 全换成 $L_0$。期望的模至多 $C_k(\epsilon/\delta)^a$。把 $I$ 二等分，将每份的 $L$ 换为该份左端的值，逐次二等分直到每份为一点。若新份长度为 $r$，其 $Z$ 平均的二阶范数至多 $C_k(\epsilon/r)^a$，两次 $L$ 的差至多 $C\sqrt r\|Pv\|$。对每一份分别用 Cauchy–Schwarz，再按份长加权。因此
$$
        W_q(v)
           \le C_k\left((\epsilon/\delta)^a+
             \sum_{r=\delta/2,\ldots,\epsilon}
                     (\epsilon/r)^a\sqrt r\|Pv\|\right)
           \le C_k(\epsilon/\delta)^a(1+\sqrt\delta\|Pv\|).
$$
取最大的二进 $\delta\le (10/h+\|Pv\|^2)^{-1}$，得 (1)。若没有这样的 $\delta$，用 $W_q(v)\le1$ 即可。

[二点的完整行列式估计](../lattice/point.md#真空一条带荷腿)与[固定盒两面界](../convex/upper.md#结论)给 $H_q\asymp(\epsilon/h)^{2\Delta_1}$，包括有界格步距离，故有 (2)。非齐次表按[真实倾斜的逐站序](../guard/source.md#任意逐站有界质量)将 $W_q(v)$ 上推至齐次上盖，$H_q$ 下推到齐次下盖。两端的参考配分在给定紧盒内一致可比。此步不需将非齐次律本身平移。

## 小窗和同时缩短的点对

令 $v$ 支在物理半径 $r\le1$ 的球内，$\epsilon\le r$，$w$ 为任意实源，$\|Pw\|\le M$。则对 (2) 的点对有
$$
      \boxed{\quad
      |F_q(w+v)-F_q(w)|
       \le C_M\sqrt{r(1+\log^+(h/r))}\,\|v\|
                             +C r\|v\|^2 .
          \quad}                                                   \tag{4}
$$
对固定互离的二点、四点可将 $h$ 换成一，常数再依赖间距下界。特别这在相应点数下把[一般小窗 (13)](../guard/compensate.md#小立方上只余-maxwell-项)中的任意小幂损失改为平方根对数。当点间距不大于测试半径时，连该对数也不需要。

事实上 $A(v)\le C r\|v\|^2$，见[小盒极化 (9)](../guard/charge.md#真空亏量在小盒上的大小)。记 $b=\sqrt r\|v\|$，$D=1+\log^+(h/r)$。由[实源协方差下界](../gauge/duplicate.md#扇区与源)，$g(t)=F_q(w+t v)$ 满足 $g''\ge-C b^2$。$g(0)\ge-C_M$ 由[扣除 Coulomb 后的二阶估计](../guard/compensate.md#记号和结论)及 Jensen 得到。若 $b>0$，取 $T=\sqrt D/b$，(2) 给 $g(\pm T)\le C_M D$，故 $|g'(0)|\le C_M b\sqrt D$。这给所需下界。上界在 $T\ge1$ 时对 $g(t)+C b^2 t^2/2$ 在 $0,T$ 之间作凸插值。若 $T<1$，由 (2) 本身即得
$g(1)-g(0)\le C_M(D+\log(1+b^2))\le C'_M b^2$。零窗显然。这里没有把协方差下界当成上界。

还可在 $r$ 与 $h$ 可比时用强度 $r^{-1/2}$ 的窗。若 $\|v\|\le M r^{-1/2}$，则 $|F_q(w+v)-F_q(w)|\le C_M$。也就是说，压在相反点对上的这类真实磁通源的对数母函数，在扣去确定项后与 Maxwell 平方项之差一致有界。这里没有计算其一般形状的有界余项。
