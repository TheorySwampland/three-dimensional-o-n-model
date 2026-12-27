# 把一组闭壁二阶费用换成正底的一次矩

**条件推导，待复核。** 沿用[闭壁预测](dome.md)，不用假设各个中间实现都共形。只在该处的最终选择上工作。取
$$
 A=[-1/4,1/4]^2\times[-2,-1],\qquad
 B=[-1,1]^2\times[-3,-1/2],\qquad
 A_s=s A,\quad B_s=s B .
$$
这里 $B_s$ 也离开平面。沿用[平面附加参数](../fixed/test.md#条件独立的多份试验)并记
$$
 Y=W\int_{[0,1]}r^{-1}\,d\lambda_x(r),\qquad
 I_s=\int\frac{W_{A_s}^2}{r d_{B_s}}\,d\nu
          =\int\frac{W_{A_s}^2}{W_{B_s}}Y\,dq .
$$
$0^{-1}=+\infty$。每一项都可以由[任一闭壁的下界 (4)](dome.md#平面以外只加远处五个面)估计，
$$
                I_s\le\liminf E_p\left[
                    E_p[Z_{A_s}\mid S_{B_s}]^2\right].             \tag{1}
$$
当前只需 $S_{B_s}$ 外沿 $B_s$ 到 $\Pi$ 之间有空隙，无需 $B_s$ 贴面。

## 缩小盒的两次根号

取一列 $s_0>s_1>\cdots$，且 $4s_{j+1}\le s_j$。若
$$
          \boxed{\quad
           \sum_{j\ge0}2^{-j}\big[
                  \log(1+I_{s_j})+\log(s_j/s_{j+1})\big]<\infty ,
                     \quad}                                       \tag{2}
$$
则没有 $r=0$ 的质量，且
$$
               \int\psi_{2s_0}Y\,dq<\infty .                       \tag{3}
$$
尤其可在 $s_j=4^{-j}$ 用 (1) 的任意固定多项式上盖。这里只问朝负时间半空间内严格收缩的一串盒，每只盒的内外空隙占固定比例。

确实由 $I_{s_0}<\infty$，$W_{A_{s_0}}>0$，得 $\lambda_x(\{0\})=0$，$Y$ 几乎处处有限。以 $S_l=e^{-l H}$ 记平面热步，$U_z$ 为水平平移。由[余量过度性 (2)](../pairball/excess.md#结论)及 $S_l W\le W$，有 $S_l Y\le Y$。
由[水平平移保持倒数振幅](../pairball/lifetime.md#空间平移与任意大尺度)，$U_zY=Y$。这是在扩大空间对 $W/r$ 作物理条件平均，平移保持物理子空间及其正锥，故对非负函数的条件平均可先截断再单调放开。因而
$$
     Y_N=Y\wedge N W,\qquad S_l Y_N\le Y_N,\quad U_zY_N=Y_N .
$$
写 $\psi_a=(2a)^{-3}L_a v$ 为时间距 $a$、水平位置为零的正底点。由 $S_l\psi_a=\psi_{a+l}$，
$$
  M_a(N)=\langle\psi_a,Y_N\rangle
       \quad\text{随 }a\text{ 下降或不变},\qquad
  M_a(N)\le N/(2a)^3 .
$$
这里用[保球权](../fixed/weight.md#积分与保测变换)给 $L_a W=W,\ \langle v,W\rangle=1$。热步自伴性的上述使用也可在两槽先取非负截断，按单调收敛放开。

对单个尺度用 Cauchy，
$$
 \begin{aligned}
   c s^6 M_{2s}(N)^2
       &\le\langle W_{A_s},Y_N\rangle^2\\
       &\le I_s\,\langle W_{B_s},Y_N\rangle
        \le C I_s s^3 M_{s/2}(N).
 \end{aligned}                                                     \tag{4}
$$
两端只用平移不变与各自时间区间，故常数为固定几何量。记 $U_j=(2s_j)^3 M_{2s_j}(N)$。由于 $2s_{j+1}\le s_j/2$，
$$
       U_j^2\le C I_{s_j}(s_j/s_{j+1})^3 U_{j+1},\qquad U_j\le N .
$$
于是
$$
       \log(1+U_0)
          \le \sum_{j=0}^{n-1}2^{-j-1}\log
                   \left[C'(1+I_{s_j})(s_j/s_{j+1})^3\right]
                   +2^{-n}\log(1+N).
$$
先固定 $N$ 送 $n\to\infty$，再送 $N\to\infty$，得到 (3)。这里每次都在只需普通一次矩的下一张表上开根，未先把 $Y$ 判为在任一点可积。

## 一种固定形状的驻定判据

在[最外层单位的极小系](../fixed/station.md#结论)上取任一不变概率。设 $\mathcal E=\{\omega:I_1^\omega<\infty\}$。则在其不变饱和
$$
                    \bigcup_{j\in\mathbb Z}\vartheta^j\mathcal E
$$
中几乎处处，(3) 对每一 $a=2s_0>0$ 都成立。于是该处[无限占据的调和投影](../fixed/profile.md#可能的损失仅由调和部分造成)为零。特别，在遍历概率上只需 $I_1$ 在正质量的样本中有限。这一步可用 (1) 单个形状的二阶上盖，甚至无须它可积或有预给的共同界。

由[截幅的加倍 (4)](../fixed/station.md#真实截幅的加倍式)对 $b_k$ 的证明，对于每个整数 $l$，
$$
                     I_1^{\vartheta^l\omega}=I_{2^l}^\omega .
$$
这个等式允许取无穷。确实 $1/r$ 可用 $\sum_{j\ge0}(1-r)^j$ 的部分和递增逼近，另把 $1/d_B$ 截在有限常数，由对各 $b_k$ 的等式和 $L_s W_A=W_{A_s}$ 逐项得到。连续性同样说明 $I_1$ 是扩充值的下半连续函数。此步只用该处第一式，未预排除端值无穷的分支。

对各整数 $K\ge1$ 用倒向逐点遍历定理于 $\{I_1\le K\}$ 的指标。极限是到不变事件域的条件平均；它在该集的不变饱和上几乎处处严格正，因为在条件平均为零的部分上积分原指标为零。故在所称饱和中几乎处处有某个有限 $K$，使
$$
                 \{l\in\mathbb N:I_{2^{-l}}\le K\}
$$
有严格正的自然密度。按升序每隔一项取一个 $l_j$，则 $l_{j+1}\ge l_j+2$ 且 $l_j=O(j+1)$。令 $s_j=2^{-l_j}$，得 (2)。从任意后缀起算，再用 $M_a(N)$ 单调，便得到全部 $a>0$ 的 (3)。

最后在上述不变部分，几乎处处 $Y$ 有限，令 $Y_\infty=\lim_{s\to\infty}S_sY$。它热调和、水平平移不变。按单调极限及对任一固定正时间的可积上盖，$Y_\infty^{\vartheta\omega}=L_2^*Y_\infty^\omega$。在 $r>0$ 的扩大角图上，$Y_\infty$ 是[无穷占据项](../pairball/lifetime.md#结论)投回物理角后的量，证明只用 $Y$ 几乎处处有限和 $\lambda_x(\{0\})=0$。由 $J=\langle\psi_1,Y_\infty\rangle<\infty$ 及 $J\circ\vartheta=8J$，不变概率下必有 $J=0$，可测性及这一步如[驻定律上的矩](../fixed/station.md#驻定律上的矩)。故 $Y_\infty=0$，扩大图上的非负投影源也为零。

反过来，若 $\int\psi_a Y<\infty$ 对某个 $a>0$ 成立，则每个 $s\ge a$ 有
$$
                   I_s\le\langle W_{A_s},Y\rangle<\infty
$$
由 $W_{A_s}\le W_{B_s}$ 及同一单调性即可。因此在不变概率下，一只内盒和一只外盒所给的 $I_1$ 的有限性，经尺度平移，准确检验正底一次矩的有限性。

本页未取得 (1) 右端统一上盖。即使已排除无限占据，仍有[有限时间无标记退出](../fixed/interval.md#在一张面上加权后向过去读)要处理。
