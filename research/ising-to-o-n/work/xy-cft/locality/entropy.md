# 任意增权下的倒序半空间与精度补缝

**研究推导，待复核。** 取[四次迹有限](schatten.md)的三维最近邻自由 XY 非高斯伸缩协变磁极限及观测测度 $\mu$，二点无接触，$1<q=2\Delta<2$。令 $X$ 为与观测支撑有正距离的闭凸集内全部真实磁记录，或其独立随机后处理。以 $Y_t=\sqrt t\,U+N$ 表格胞磁信号及独立标准噪声，$P_t$ 为 $(X,Y_t)$ 的联合律，$\lambda$ 为 $X$ 边缘，$A=E UU^\top$，$\Gamma_t=\mathcal N(0,I+t A)$。对每张二进格胞表及任意增权 $Q\ll P_t$，有
$$
    \boxed{\qquad
       D(Q\Vert\lambda\otimes\Gamma_t)
                      \le C_* D(Q\Vert P_t)+C_T,\qquad 0<t\le T .
                 \qquad}                                           \tag{1}
$$
$C_*$ 只用分隔所需的固定平面数，**不依赖 $T$**。$C_T$ 可依赖全部几何、场及 $\mu$，对该测度的子测度一致。因此存在不依赖 $T$ 的 $b>1$，完整报告密度相对 $\lambda\otimes\Gamma_t$ 的 $b$ 阶范数在 $t\le T$ 上一致有界。与[平均熵的补缝](posterior.md)相比，这里保留了对整个实验的任意增权，特别可以选择罕见报告。然后可用[高低频分开](likelihood.md)提高到全部正矩。

## 随机删表后的熵

取格边长 $h$。沿[倒序半空间](posterior.md#倒序半空间)选 $m$ 张带有独立随机平移的平面，$m$ 及平移区间仅由分隔几何决定。在 $h\le\delta\le c_0$ 时删去碰到任一平面 $\delta$ 邻域的格胞，每个坐标被删概率至多 $C\delta$。记 $J$ 为保留表，按倒序读取相应 $m$ 批，允许空批。对 $0<r\le T+1$ 的实验和任意增权 $Q_r$，设 $H_r=D(Q_r\Vert P_r)$，则
$$
 D((Q_r)_{X,Y_{r,J}}\Vert \lambda\otimes\Gamma_{r,J})
                          \le C_0 H_r+C_T\delta^{-q}.              \tag{2}
$$
$C_0$ 也与 $T$ 无关。先把 $\Gamma_{r,J}$ 换为各批匹配高斯的乘积 $\widetilde\Gamma$。按熵链式法则，对各批取 $Z$ 为 $X$ 和已经读完的报告。它们均为相应近侧真记录与独立噪声的函数。用[增权后验双抽样 (1)](tilt.md)固定 $\epsilon=1$，边缘增权只需按已用坐标的密度提到完整信号和噪声。故每一份条件熵至多 $3 H_r+C_T\delta^{-q}$，初始 $X$ 至多支付 $H_r$。

说明换回联合匹配高斯只另付 $C H_r+C_T\delta^{-q}$，其中 $C$ 为绝对常数。两高斯协方差 $B,\widetilde B$ 的差是批间核，满足
$$
          \|B-\widetilde B\|_{S_1}\le C_T\delta^{-q} .
$$
$S_1$ 为迹范数。任意两批均隔着其中一张平面，各格胞距平面至少 $\delta$。跨批核是沿这张平面取反射内积的两张向量表之积。质量为 $v_i$ 的归一格胞窗，反射平方范数至多 $C v_i\delta^{-q}$。故两张表各有 Hilbert–Schmidt 范数至多 $C\delta^{-q/2}$，相乘即得。由预解式及在两协方差之间积分，对数行列式之差及 $D=\widetilde B^{-1}-B^{-1}$ 的迹范数亦至多 $C_T\delta^{-q}$，同时 $\|D\|\le1$。

换参考留下的二次项至多 $Y_{r,J}^\top |D|Y_{r,J}/2$。在真律下，对任意坐标向量 $u$，
$$
                 \log E e^{u\cdot Y_{r,J}}\le \|u\|^2+C_T
$$
由[正窗单位球 (2)](schatten.md#四次迹给出足够多的上质量点)及独立噪声。取独立标准高斯 $g$，以 $u=c |D|^{1/2}g$ 代入再积分，$c$ 为小绝对常数。高斯行列式给
$$
             \log E e^{c' Y_{r,J}^\top |D|Y_{r,J}}
                   \le C_T+C\operatorname{Tr}|D|\le C'_T\delta^{-q}
$$
其中 $c'>0$ 绝对固定。按熵变分转到 $Q_r$，即得 (2)。

## 对增权的实验插入较高精度

固定所求的 $t>0$。先取 $dQ/dP_t=f(X,Y_t)$ 为正、上下有界且在报告坐标上光滑、各阶导数有界。对 $r\in[t,T+1]$，从 $Y_r$ 作高斯降级到 $Y_t$，设
$$
    f_r(x,y)=E_N f\big(x,\sqrt{t/r}\,y+\sqrt{1-t/r}\,N\big),
            \qquad dQ_r=f_r\,dP_r .
$$
于是 $Q_t=Q$，$H_r\le H_t$。写 $p_r$ 为 $P_r$ 对 $\lambda$ 乘 Lebesgue 的密度，$b_r$ 为 $\Gamma_r$ 对 Lebesgue 的密度，
$$
       g_r=\log(f_r p_r/b_r),\qquad
       D_r=D(Q_r\Vert\lambda\otimes\Gamma_r),\qquad
       F_r=D_r-2H_r.
$$
这里有补缝所需的精确方向
$$
                 4r F'_r\ge E_{Q_r}|\nabla g_r|^2 .                 \tag{3}
$$
确实令 $L=\Delta_y-y\cdot\nabla_y$，$L^*$ 为对 Lebesgue 的伴随。因降级关系，
$$
        2r\partial_r f_r=L f_r,\qquad
        2r\partial_r p_r=-L^*p_r,\qquad
        2r\partial_r b_r=-L^* b_r .
$$
直接对 $\int f_r p_r g_r$ 微分，并用 $L(e^{g_r})=e^{g_r}(Lg_r+|\nabla g_r|^2)$，得到
$$
 \begin{aligned}
   2r D'_r&=E_{Q_r}(|\nabla g_r|^2-2\nabla g_r\cdot\nabla\log f_r),\\
   2r H'_r&=-E_{Q_r}|\nabla\log f_r|^2.
 \end{aligned}
$$
相减配方得 (3)。这些积分先在固定维数、远离零精度的闭区间内作。为明确分部积分，可先取半径趋无穷的光滑截断。$\nabla\log p_r=-Y_r+\sqrt r E[U\mid X,Y_r]$，$\partial_r\log p_r$ 是给定报告后 $U\cdot(Y_r-\sqrt r U)/(2\sqrt r)$ 的均值。由 Jensen，
$|\log p_r|\le C(1+|Y_r|^2+E[|U|^2\mid X])$，常数可依赖维数。故截断中所需的固定阶矩都由原实验的磁矩及高斯矩控制，边界项趋零。

## 由真参考的条件熵补回

对任意删表，其余坐标及 $X$ 给定后，参考下被删坐标仍是高斯，条件协方差至多 $\|I+rA\| I$。由高斯对数 Sobolev 不等式，
$$
      D_r-D((Q_r)_{X,Y_{r,J}}\Vert\lambda\otimes\Gamma_{r,J})
                 \le \tfrac12\|I+rA\|
                           E_{Q_r}\sum_{i\notin J}|\partial_i g_r|^2.
$$
这里的高斯不等式可用标准白化后沿 $e^{sL}$ 积分熵耗散得到。正密度 $u$ 的熵导数为 $-\int |\nabla u|^2/u$，由梯度交换 $\nabla e^{sL}=e^{-s}e^{sL}\nabla$ 及 Cauchy，时刻 $s$ 的耗散至多初值乘 $e^{-2s}$；积分得 $1/2$，截断及光滑逼近给一般情形。

对删表取平均，用 (2)、(3) 得
$$
           F_r\le C_0 H_t+C_T\delta^{-q}+C_T\delta F'_r .
                                                                    \tag{4}
$$
另有 $D_r\le C H_t+C_T h^{-3}$，$C$ 为绝对常数。确实 $p_r$ 至多为标准噪声密度的最大值，故 $\log(p_r/b_r)\le C_T h^{-3}+|Y_r|^2/2$。这次把前节的指数估计用于 $D=I$ 和全部格胞，维数至多 $C h^{-3}$，再作熵变分即可。

增大 $C_0$ 至也盖住这个绝对常数。令 $G_r=F_r-C_0 H_t$，它非减且 $G_r\le C_T h^{-3}$。如[未增权的补缝](posterior.md#倒序半空间)，固定 $a>3$，当 $G_r$ 足够大时取 $\delta=(2C_T/G_r)^{1/a}$，必在 $[h,c_0]$ 内。由 (4) 得 $G'_r\ge c_T G_r^{1+1/a}$。从 $t$ 到 $T+1$ 至少有一单位长度，积分得 $G_t\le C'_T$，即 (1)。

最后以有界密度截断，再加小正常数、按有限 $X$ 分割及报告坐标光滑逼近，可使 $Q$ 在总变差中收敛且右侧熵收敛。由左侧下半连续性得一般增权。用[似然变分](tilt.md#从熵变分回到似然)及格胞密度鞅，得任意固定 $1<b<1+1/(C_*-1)$ 的完整报告上界。
