# 双根触面与真面余张量的行列式

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点，先取原温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录取[真面预测](../frame/predict.md#结论)的子列，且整核饱和 $K=4\alpha^2G^2$。下面把正交补的条件二阶矩用在两根**各自触面**的概率。代价是要估计两条不同闭迹的共同质量。下文未给出所需上界。

## 根和颜色

有限偶周期图给定坐标零面和相对面的自旋，记条件期望为 $\Pi$。取正侧根 $x_R/R\to x$，$x$ 距面 $d>0$，反射为 $\theta$，$h=G(x-\theta x)$。令
$$
 c_R=\alpha h b_R/2,\qquad
 u_R=\Pi\sqrt{2/(h g_R)}\,s_{x_R},\qquad
 X_R=\frac{\Pi(s_{x_R}s_{x_R}^\top-I/N)}{c_R}-(u_Ru_R^\top)_0 .
$$
这里下标零去迹。极限中 $u$ 是标准高斯向量，$X=2\Theta/(\alpha h)$。对任意实对称无迹阵 $L,M$，
$$
     \mathbb E[X\mid u]=0,\qquad
     \mathbb E[(L:X)(M:X)\mid u]=2\operatorname{tr}(LM).
                                                               \tag{1}
$$
这是[真面条件二阶矩 (1)](../frame/predict.md#结论)。真面各固定阶的界用[多层预测](../frame/layer.md)，不取未预测的二荷的点值极限。

在正侧条件图，以 $U^\circ$ 表 $x_R$ 上**单分量**两腿直接相接而不碰穿往分面的外场腿的权，含条件配分分母。写
$$
  T=\frac{\Pi(s_{x_R}s_{x_R}^\top)-U^\circ I}{c_R}
       =u_R u_R^\top+X_R-s_R I,\qquad
   q_R=\frac{|u_R|^2}N,\qquad
   S_R=\frac{\operatorname{tr} T}N=q_R-s_R .
$$
用[实向量协方差](../../continuity/real-wick.md#反射图和二阶球谐)得 $T|_{u_R^\perp}\preceq0$。不要求 $S_R$ 逐份非负。

取任意两根正交色轴 $a,b$，以 $T_{ab}$ 表相应矩阵元。定义
$$
      p_R=\mathbb E T_{aa}=\mathbb E S_R,\qquad
      A_R=\mathbb E T_{aa}T_{bb},\qquad B_R=\mathbb E T_{ab}^2.
$$
它们有直接的路径解释。

* $p_R$ 等于单根普通闭迹触面概率除以 $Nc_R$。
* $A_R$ 读两根 $x_R,\theta x_R$，每根两条腿在全图都配回自身，且两条路都触面。用单分量配对权除以 $c_R^2$，第一根在 $a$ 轴，第二根在 $b$ 轴。
* $B_R$ 是两根上各有一枚 $a$ 腿、一枚 $b$ 腿时的跨配，除以 $c_R^2$。两根异侧，跨配自动触面。

确实，给定分面拆成两份条件图，在每份中减去直接权正好删除避开分面的配对。回到全图，所有余项都是通常的实腿配对。第二项里两条路可共用位置，无须顶点互斥。各项非负。不变性与反射给出
$$
   B_R=\frac{\langle z_{x_R}^2\bar z_{\theta x_R}^2\rangle}{8 c_R^2}
             \longrightarrow2,\qquad
   \mathbb E S_R^2=A_R+\frac{2 B_R}N.                            \tag{2}
$$
这里 $z=s^a+\mathrm i s^b$，同色四腿比异色内配多两种跨配。也可将 $A_R$ 读为无色图中两根分别处在不同触面圈上的两处时间乘积的均值，除以 $N^2c_R^2$。

## 一个不需近场的必要条件

令 $l=N-1$，$e_R=u_R/|u_R|$，为零时任取。写
$$
    B'_R=q_R+e_R^\top X_R e_R/l,\qquad
              Z_R=(X_R|_{e_R^\perp})_0 .
$$
沿 $p_R\to p$ 的任一子列，
$$
 \boxed{\quad
   0\le p\le1-\mathbb E\lambda_{\max}(Z),\qquad
   \liminf_R (A_R+4/N-2\mathbb E S_R B'_R)\ge0 .
      \quad}                                                       \tag{3}
$$
这里取极限时包含先去体积，可以在保留各上、下极限的共同列上使用。确实，
$$
    B'_R-S_R\ge\lambda_{\max}(Z_R)\ge0,\qquad
            (B'_R-S_R)^2\ge\frac{\operatorname{tr}Z_R^2}{l(l-1)} .
$$
后式用无迹实对称阵的特征值不超过最大值，亦可展开
$\operatorname{tr}(\lambda_{\max} I-Z_R)^2
 \le(\operatorname{tr}(\lambda_{\max} I-Z_R))^2$。
由 (1) 及预测的高矩界，
$$
   \lim_R\mathbb E\frac{\operatorname{tr}Z_R^2}{l(l-1)}
       =\frac{l(l+1)-2}{l(l-1)}=1+\frac2l,
   \qquad \lim_R\mathbb E(B'_R)^2
       =1+\frac2N+\frac{2}{Nl}=1+\frac2l .
$$
所以平方不等式里的两项相消。平均一次和二次不等式，用 (2) 即得 (3)。特别这里没有对 $X$ 使用数值四阶矩常数。

## 只检验不同圈的条件

允许在两侧各加同一个镜像磁测试。取一根实轴 $n$。在 $x$ 向面平移 $3\delta$ 处的 $\delta$ 球内，按[根旁平移](../matched/probe.md#近场平移)取非负磁窗 $f_\delta$，$G(x,f_\delta)=1$，$G(f_\delta,f_\delta)\to0$。用磁单位的实向量窗 $\mathbf Y_R(f_\delta)$，记
$$
 W_t=\exp(t\sqrt h\,n\cdot\mathbf Y_R(f_\delta)),\qquad t\ge0 .
$$
在 $T$ 中把两项的分子都乘 $W_t$，条件配分分母保持不变，记为 $T(t)$。直接权仍要求两根腿相接，不碰分面也不去磁场腿。取 $a,b$ 正交且同在 $n^\perp$，令
$$
      p_R(t)=\mathbb E T(t)_{aa},\qquad
      A_R(t)=\mathbb E T(t)_{aa}T(t)_{bb}.
$$
省略了 $\delta$。这就是原来的单根、双根触面表各自在相应半边附加 $W_t$ 或 $W_t\theta W_t$。确实标记腿的颜色与新增磁腿正交，只能配回自身。等价地，对这批标记路后的**真实余图**分别乘同样的未归一磁指数矩。两项都关于 $t$ 有非负级数。计算 $T(t)_{aa}T(t')_{aa}$ 则除两条不同路外还保留两种跨配，仍关于 $t,t'$ 有非负级数。下文 $\limsup_*$ 一律依次去体积、格距，再送 $\delta\downarrow0$。

第一步有无条件等式
$$
         \boxed{\qquad \lim_* p_R(t)=p\quad(t\ge0).\qquad}         \tag{4}
$$
这里及以下均沿 $p_R\to p$ 的子列。第二步假设
$$
                     \sup_{t\ge0}\limsup_* A_R(t)<\infty .           \tag{5}
$$
则任一原真面聚点，连同 $s_R$ 取联合极限，有
$$
            \boxed{\quad s I-X\succeq0,\qquad
                          \mathbb E s=1-p .\quad}                 \tag{6}
$$
尤其在 (5) 下得到全空间压缩，$s$ 仍是未加场的同一个标量。

### 平移以后

由近场平移，在上述取限次序下有
$$
 \begin{aligned}
  \Pi(W_t\sqrt{2/(h g_R)}\,s_{x_R})&=u_R+tn+o_{L^2}(1),\\
                T(t)_0&=X_R+[(u_R+tn)(u_R+tn)^\top]_0+o_{L^2}(1).
 \end{aligned}                                                       \tag{7}
$$
第二行的下标零是对 $T(t)$ 去迹。所引平移在报告收缩后只写了一次范数，此处保留了整张真面。详述二阶使用的理由。固定 $\delta$，在根和窗之间的第二面预测磁腿及二荷。把指数换成 Taylor 多项式后，[带内磁创新 (3)](../frame/strip.md#命题)在二阶给出余张量原样保留，另乘零面预测的磁指数。多项式换回指数只用第二面预测的四阶界和磁窗的指数矩，常数这时可依赖 $\delta$。磁平方部分与一次磁腿按[真面高斯增量](../positive/mirror.md#有序平面之间的增量)计算。在所得式子中，零面所预测的磁指数在所有固定阶趋于一，因 $G(f_\delta,f_\delta)\to0$。跨面核与根的配对趋零，根的同侧平移趋于 $tn$。极限预测的高矩界即给 (7)。

取 $v_R\in n^\perp$ 单位，且垂直于 (7) 第一行的实际左边，因 $N\ge3$ 可取。实向量协方差应用到单侧改权后的条件图，得 $v_R^\top T(t)v_R\le0$。于是
$$
     T(t)_{aa}\le a^\top T(t)_0a-v_R^\top T(t)_0 v_R .
$$
两向量都垂直于 $n$，(7) 表明右端一次绝对矩的上极限与 $t$ 无关地有界。$p_R(t)-p_R(0)$ 全部非零项为正次数且系数非负。取 $0<t<T_*$，可用 $t/T_*$ 乘 $p_R(T_*)$ 作上界。先按规定次序取限，再令 $T_*\to\infty$ 得 (4)。

### 从不同圈转到全部方向

同理，(5) 蕴含对每个固定 $t$ 都有 $A_R(t)-A_R(0)\to0$。绕 $n$ 轴的正交对称性给出
$$
      \mathbb E T(t)_{aa}^2=A_R(t)+2\mathbb E T(t)_{ab}^2 .
$$
末项内的非对角元由 (7) 在二阶与 $T_{ab}$ 相同。又混合乘积按上文的正级数有
$\mathbb E T(t)_{aa} T(0)_{aa}\ge\mathbb E T(0)_{aa}^2$。故
$$
                  T(t)_{aa}-T(0)_{aa}\longrightarrow0
                                        \quad\text{于二阶} .
$$
将一个对角元放回 (7)，便得到
$$
       T(t)=(u_R+tn)(u_R+tn)^\top+X_R-s_R I+o_{L^2}(1).            \tag{8}
$$
特别 $s_R$ 二阶有界，由 (2) 与 (5) 的零剂量即知。原真面聚点上，按协方差比较将 (8) 压在 $(u+tn)^\perp$ 得到 $X-s I$ 非正。分母 $|u+tn|$ 几乎处处非零。可以同时使用正整数 $t$ 及可数稠密的 $n$，因为 (5) 对这些 $n$ 是同一批旋转不变的量，(8) 右端又只用原聚点。送 $t\to\infty$ 再用稠密性即得全空间非正。一致可积给出 (6) 的均值。

## 常数

设 (5) 成立，令 $q=|u|^2/N$，$r_N=\sqrt{1+2/N}$。对任意实数 $l$ 有
$$
 \boxed{\quad
   \liminf_R A_R\ \ge\
   2lp-l^2-\frac4N+
      \mathbb E\left[(l-q)_+^2+
             \big(r_N-(q-l)_+\big)_+^2\right].
       \quad}                                                     \tag{9}
$$
确实由 (6) 有 $s\ge\lambda_{\max}(X)\ge0$，逐份
$N(N-1)s^2\ge\operatorname{tr} X^2$。于是 (1) 给
$\mathbb E[s^2\mid u]\ge r_N^2$。计算 $\mathbb E[(q-s-l)^2\mid u]$，在 $q\le l$ 用 $s\ge0$，在 $q>l$ 用条件二阶的反三角不等式。再用 (2) 和平方的下半连续性得 (9)。

特别 $l=1$ 时，
$$
      \liminf_R A_R\ge 2p-C_N,\qquad
 C_N=\mathbb E\big[2r_N(q-1)_++(q-1-r_N)_+^2\big].                 \tag{10}
$$
因为 $\mathbb E(q-1)^2=2/N$。此常数随 $N$ 不增。事实上被积式关于 $q$ 是凸函数，且随 $r_N$ 增大而不减。把 $N+1$ 份标准高斯平方的平均写成所有删去一项的平均之平均即得。$N=4$ 时 $q$ 的密度为 $4q e^{-2q}$，故
$$
   C_4=4r_4 e^{-2}+(5/2+r_4)e^{-2(1+r_4)}<0.71 .
$$
因此若另有
$$
                   \limsup_R A_R\le p^2,                            \tag{11}
$$
四分量即有 $p\le1-\sqrt{1-C_4}<1/2$。若对所有根距均有 (5)、(11)，则结合[四分量三点上界](../frame/bound.md#四分量饱和时单圈三点至多两份-wick-值)，已与[半空间正测试](../frame/half.md#半空间内的正测试)矛盾。具体地，该处 (2) 首行的系数多乘 $p$，第三行的上界多乘二，故它的 (3) 仍成立。

(11) 是不同触面圈的负相关要求。(5) 只需控制在每个固定近场下的两圈质量，且先在格距和近场尺度上取限。只知道单根的 (4) 还不能直接用于两圈。若有 (5)，但缺少 (11)，也可按 (10) 容许 $N=4$ 时在 $p^2$ 以上另有 $0.04$ 的余量。以上推导未假设一般球面图上的增边单调性。
