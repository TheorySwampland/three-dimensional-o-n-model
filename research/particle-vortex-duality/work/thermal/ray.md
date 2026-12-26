# 多磁词的共同频率在右半平面上的延拓

**研究推导，待复核。** 在[好尺度 (2)](rapidity.md)取 $S$。固定 $k$，$m=2k$，选 $m$ 枚单位磁腿，荷与 $t,x$ 格点坐标任意。让 $y$ 轴位置分别为 $y_1,\ldots,y_m\in\mathbb Z$，相应期望记为 $C(\mathbf y)$。允许有界个这样的期望取固定线性组合。以下常数不依赖 $t,x$。给定有界实向量 $\mathbf a=(a_1,\ldots,a_m)$，$W\ge4$ 固定，
$$
 \begin{aligned}
       w(v)&=\exp[-(1+v^2/W^2)^{1/4}],\\
       \Phi(\mathbf v)&=\prod_{i=1}^m w(v_i)
                   \prod_{0\le i<j\le m}(v_j-v_i)^{2M},
                           \qquad v_0=0 .
 \end{aligned}
$$
实轴上用正四次根，复延拓用主支。$M$ 是稍后取定的大整数。定义
$$
       f_S(u)=\frac1{S^m g(S)^k}
                     \sum_{\mathbf y\in\mathbb Z^m}
           C(\mathbf y)\Phi(\mathbf y/S)e^{-i u\,\mathbf a\cdot\mathbf y/S}
                            \qquad(u\in\mathbb R).                   \tag{1}
$$
则存在只依赖 $\mathbf a$ 上界及 $m$ 的 $c>0$，使 (1) 的正实半轴读数在 $\Re z>0,\ |z|<c S$ 有全纯延拓，满足
$$
 \boxed{\qquad |f_S(z)|\le C\left(\frac{|z|}{\Re z}\right)^B .
               \qquad}                                               \tag{2}
$$
常数允许依赖 $W,M$ 及好尺度的幂次。这里的格点和没有换成近似积分。

## 顺着 $y$ 轴排序

将 $m$ 枚点和第零枚虚点按 $y$ 坐标严格排序。相同位置的项为零。对每种顺序，$v_i=y_i/S$ 由 $m$ 个正间距 $h_j$ 作整数线性变换得到，行列式模一，每一差 $v_i-v_l$ 都是若干连续间距之和或其负数。称相位变换后的系数为 $\alpha_j$，即 $\mathbf a\cdot\mathbf v=\sum\alpha_j h_j$。

去掉虚点，按此顺序在 $y$ 时间轴作通常磁词，两个磁腿间的传播是 $T^{S h}$，其中 $h$ 是相应间距或跨过虚点的两间距之和。把它在 $\Re h_j>0$ 作谱延拓，记为 $\mathcal C(\mathbf h)$。实格点上恰是 $C(\mathbf y)$。若每个 $h_j=r_j e^{i\theta_j}$ 以 $\cos\theta_j\ge b>0$ 取值，则由[逐腿的复磁矩](strand.md)有
$$
   \frac{|\mathcal C(\mathbf h)|}{g(S)^k}
              \le C b^{-B_1}
                            \prod_{j=1}^m (1+r_j^{-k d_0}).
                                                                    \tag{3}
$$
只要取 $d=S b\min r_j$，当 $d$ 很小时也可直接用乘子收缩。虚点若在最外面，无需为它留时间传播。

## 格点和的全部频率

在此排序的正象限写 $H(\mathbf h)=\mathcal C(\mathbf h)\Phi(\mathbf v(\mathbf h))/g(S)^k$，其余区域置零。$H$ 沿边界连续为零。每个相邻间距都自带一份 $h_j^{2M}$。在上述复射线上
$$
 |H(\mathbf h)|\le C b^{-B_1}
       \prod_{j=1}^m
          \left[(1+r_j)^{B_2}\min(1,r_j^{2M-kd_0})
                                        e^{-c' b^{1/2}\sqrt{r_j}}\right].
                                                                    \tag{4}
$$
事实上 $v_i$ 在正或负实半轴旋转不足 $\pi/2$ 的扇形内，不会遇到 $w$ 的割线。$\Re (1+v_i^2/W^2)^{1/4}\ge c_W\sqrt{|v_i|}-C_W$，且每个间距的实部不大于某个 $|v_i|$。取 $2M-k d_0>4$。

对实 $0<u<cS$，Poisson 求和将 (1) 的这一顺序精确写成
$$
           \sum_{\boldsymbol\ell\in\mathbb Z^m}
           \int_{\mathbb R_+^m} H(\mathbf h)
              \prod_{j=1}^m e^{i(2\pi S\ell_j-u\alpha_j)h_j}
                                                       \,d^m h .     \tag{5}
$$
可先作周期化，连续及局部一致收敛由实轴的尾和零边界保证。其 Fourier 级数绝对收敛由下面对各项的估计给出，所以可在零点取值。

把 (5) 中 $u$ 改为 $z$。$\ell_j\ne0$ 时将该射线转到 $\theta_j=\operatorname{sgn}(\ell_j)\pi/4$，则相位模至多 $e^{-c''S|\ell_j|r_j}$，只须最初 $c$ 足够小。$\ell_j=0$ 时选 $\theta_j=-\arg z$，则相位模为一。这些取法允许用 $b=2^{-1/2}\Re z/|z|$。由 (4)，非零指标的积分各有 $(S|\ell_j|)^{-2}$ 上界，其余仅付 $b^{-1}$ 的固定幂，总和给 (2)。

说明射线的全纯拼接。$\ell_j\ne0$ 时对正实 $z$ 可逐个变形，由 (4) 与指数衰减，无限远圆弧消失。零指标且 $\alpha_j\ne0$ 时，在每个内点附近可将所取射线再向使 $-\alpha_j z h_j$ 具有正虚部的方向微调，取得相位严格衰减，邻域上同一射线可用。两个容许取法之间直接作扇形变形，回到边界取法也成立。$\alpha_j=0$ 时不需随 $z$ 改变。小圆弧由 $2M-kd_0>4$ 消失，大圆弧用 (4)。所以 (5) 给出要求的延拓。

## 加强一段频率的衰减率

以下为配合 (2) 使用的推论。设 $n=n_R\to\infty,\ n=o(S)$，固定 $0<a<1<b$、$\eta>0$ 和 $\kappa$ 的正上界。对某个 $\epsilon>0$ 以及足够大的固定 $D$ 有
$$
 \begin{aligned}
          |f_S(u)|&\le C e^{-(\kappa-\epsilon)u}
                                       &&(1\le u\le Dn+1),\\
          |f_S(u)|&\le C e^{-(\kappa+\eta)u}
                                       &&(a n\le u\le b n).
 \end{aligned}                                                       \tag{6}
$$
可以先定 $\delta_*>0$，再定充分小的 $\epsilon$ 和充分大的 $D$，只用 $a,b,\eta$ 及 $\kappa$ 上界，使对每个固定 $u>1$ 有
$$
               \limsup_R |f_S(u)|\le
                    C'(1+u)^B e^{-(\kappa+\delta_*)u}.               \tag{7}
$$
$C'$ 可随 (2)、(6) 的常数改变，若它们一致，则 (7) 也一致。下文限于 $\kappa>\epsilon$，实际使用时 $\kappa$ 有正下界。

令 $F(z)=e^{(\kappa-\epsilon)z}f_S(z)/(K(1+z)^B)$，$K$ 足够大，使 $\log|F|$ 在 $\Re z=1$ 的可用部分、实段 $[1,D n+1]$ 上皆至多零。以 $1$ 为心、半径 $Dn$ 的右半盘内粗界为 $C_0 Dn$，$C_0$ 只用 $\kappa$ 上界。在上、下两象限分别作次调和估计，对 $|z-1|\le D n/2$ 得
$$
                      \log|F(z)|\le C_1 |z-1|^2/(Dn).
$$
例如将单位象限盘平方映至上半盘，半圆弧的调和测度在半径 $r$ 处至多 $C r$，用全盘中上下半弧分别取 $1,-1$ 的 Poisson 延拓即得。

取 $A>2b+2$，$D>2A$。在半径 $An$ 的右半盘去掉实段 $(z-1)/n\in[a',b']$，其中 $a<a'<b'<b$。去掉段的上界为 $-\eta a n$，外弧上界至多 $C_1 A^2 n/D$。在实点 $u>1$，对充分大 $R$，小段的调和测度至少 $c_A(u-1)/n$，外弧调和测度至多 $C_A(u-1)/n$。后者由无割线半盘即可，前者先在缩放后的固定内半圆中段用正调和函数的正下界，再用半盘的 Poisson 公式传至原点附近。故
$$
          \log|F(u)|\le
             (-c_A\eta a+C_A C_1 A^2/D)(u-1).
$$
先使 $D$ 大到保留一半负项，再取 $\epsilon<c_A\eta a/4$ 得 (7)。两层半盘先后使用，避免仅从正频短段向原点直接延拓而丢掉原有的 $\kappa$ 斜率。
