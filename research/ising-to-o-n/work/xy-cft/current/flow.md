# 有向删圈在小亏损下逼近确定的预测核

**一般有限图估计，研究推导待复核。** 不停根时的[固定剂量估计](../separated/stability.md)已经给出确定预解式及定量误差，[多腿](../separated/multi.md)也已处理。这里从[保留背景的单圈删除](background.md)出发。给定一张非负势表，把一行或一列首次过大的位置从后续根选择中拿掉。即使有向核不是对称矩阵，原图的四点亏损趋零时，两种方向的行响应也同时集中。下文不要求随机余图中的普通无背景四点单调，不用二点核的局部平方可积。

## 尺度及取根

初态为任意有限铁磁 XY 图，全部半径一，背景零。在点集 $V$ 上读出二点矩阵 $G$，$N=|V|$，$Y=\mathbf1_V$。底图可以远大于 $V$。设 $X>0$，并记
$$
   GY\le C_0 X Y,\qquad a=X/N,\qquad
   \epsilon=\frac{L^0_{YY;YY}}{(NX)^2},\qquad
   r(B)=\frac1{NX}\sum_{i,j\in V}G_{ij}\min(1,G_{ij}/(Ba)).
$$
$L^0$ 是[初始四点亏损](background.md#状态和结论)。只对 $V$ 内的点作矩阵乘法。换言之，读数都延拓为外面取零的窗。

用 $K_s$ 表[单圈删除](background.md#只删一个角层)中时刻 $s$ 的有向核，$K_0=G$。令
$$
    U_i(s)=(K_sY)_i/X,\qquad W_i(s)=(K_s^{\mathsf T}Y)_i/X,\qquad
    \tau_i=\inf\{s:\max(U_i(s),W_i(s))>M\},
$$
$M>2C_0$ 固定。给定 $0\le v_i\le1$，以下 $v$ 也表对角矩阵。在时刻 $s$ 对尚未停止的位置 $x$，以速率
$$
                         2 v_x p_x(s)^2/X                         \tag{1}
$$
在 $x$ 删一圈。已经停止的位置永不再取作根，但它的有向行列仍随别处的删除而改变。后续条件律只需按新半径、整数背景重抽真空。总速率至多 $2N/X$，有限时间内几乎处处只有有限次更新。

## 行逼近

给定实向量 $|u|\le Y$，置
$$
         c=G u/X,\qquad h_s=u+s v c,\qquad
         R_i(s)=(K_s h_s)_i/X-c_i,\quad
         S_i(s)=(K_s^{\mathsf T} h_s)_i/X-c_i .
$$
则对固定 $T<\infty$、任意 $B\ge1$，
$$
 \boxed{\quad
    \sup_{0\le s\le T}\frac1N\sum_{i\in V}
       \mathbb E\big[|R_i(s)|+|S_i(s)|\big]
             \le C\,\sqrt{B\epsilon+r(B)} .
       \quad}                                                     \tag{2}
$$
$C$ 只依赖 $C_0,M,T$。特别地，在 $\epsilon\to0$ 且 $r(B)$ 的上极限随 $B\to\infty$ 趋零的图列上，(2) 右侧可以趋零。

### 停止前的噪声

把 $R_i,S_i$ 各自在 $\tau_i$ 停住，包括越过门槛的那一跳。由[有向跳变式 (2)](background.md#状态和结论)，$R_i$ 的停止鞅部分 $H_i$ 的可预测二次变差在 $i$ 尚未停止时具有密度上界
$$
          \sum_{x\ {\rm 未停}} \frac{v_x K_{ix}}{X^3}
                                      L_{ix;h_s h_s}.               \tag{3}
$$
省略时刻时，右侧各量均取跳前值。半径分母已与 (1) 抵消。$S_i$ 的鞅部分 $\widehat H_i$ 有转置的界。这里的鞅从零出发，由各次跳变减去其条件速率积分得到。二矩可先对跳数作截断，以下有限的积分上界给平方可积性。各 $K_{ix},K_{ix}^2,L_{ab;cd}$ 的上鞅结论在此过程也成立，因两跳间状态不变，各根的条件均值都不增。也可用速率 $2N/X$ 的固定时钟加空步证明。

有 $|h_s|\le(1+TC_0)Y$，故 $L_{ix;h_s h_s}\le C L_{ix;YY}$，而 $i,x$ 均未停时 $L_{ix;YY}\le 2M^2 X^2$。对 $K_{ix}\le Ba$ 的部分用前一个界，求和后用 $\mathbb E L_{YY;YY}\le L^0_{YY;YY}$。对余下部分用后一个界及
$$
  \mathbb E[K_{ix}\mathbf1_{\{K_{ix}>Ba\}}]
                             \le\min(G_{ix},G_{ix}^2/(Ba)).
$$
于是
$$
    \frac1N\sum_i\mathbb E\big[H_i(T)^2+\widehat H_i(T)^2\big]
                                \le C(B\epsilon+r(B)).             \tag{4}
$$

### 停止的费用

记
$$
    E_u(s)=\frac1N\sum_i
        \mathbb E\big[ |R_i(s\wedge\tau_i)|+|S_i(s\wedge\tau_i)|\big],
    \quad
    A(s)=\frac1N\sum_i\mathbb E
        [\mathbf1_{\{\tau_i\le s\}}(1+U_i(s)+W_i(s))].
$$
有
$$
                          A(s)\le C E_Y(s).                         \tag{5}
$$
事实上 $U_i,W_i$ 都是非负上鞅，故在 $A$ 中可将各读数放大到停止时刻的平均。对 $u=Y$ 有 $h_s\ge Y$，于是该时刻的 $R_i,S_i$ 分别至少是 $U_i-C_0,W_i-C_0$。过门槛的一项至少是 $M-C_0>M/2$，所以绝对值和控制停止时的 $1+U_i+W_i$。这一估计包括最后一跳可能越过门槛很远的情形。

### 有向漂移

按秩一平均损失和 (1)，$K$ 的漂移是 $-K v \mathbf1_{\{\tau>s\}} K/X$，中间的指示取对角阵。故在 $i$ 未停时，$R_i$ 的漂移为
$$
       -\sum_{x\ {\rm 未停}}\frac{v_x K_{ix}}X R_x
              +\sum_{x\ {\rm 已停}}\frac{v_x K_{ix}}X c_x.         \tag{6}
$$
对 $S$ 用转置。第一项按 $i$ 求绝对值和时，未停根 $x$ 的列和 $W_x\le M$。第二项对已停根用 $|c_x|\le C_0$ 和 (5)。取期望、除以 $N$，并用 (4) 及 Cauchy 控制鞅项，得
$$
        E_u(s)\le C\sqrt{B\epsilon+r(B)}
                  +C\int_0^s (E_u(t)+E_Y(t))\,dt .
$$
先取 $u=Y$ 再取一般 $u$，用 Grönwall 不等式。最后在已停行上，实际时刻的 $|R_i|+|S_i|$ 至多是 $C(1+U_i+W_i)$，再用 (5) 即得 (2)。全过程没有对两个有向行值之积定号。

## 正势的预解式

取列使 $C_0$ 有界、$\epsilon\to0$ 且
$\lim_{B\to\infty}\limsup r(B)=0$。写 $A=G/X$。给定任意 $|f|\le Y$，固定 $s\ge0$，则
$$
 \boxed{\quad
    \frac1N\sum_{i\in V}\mathbb E
       \big| (K_s f)_i/X-(Q_s f)_i\big|\longrightarrow0,
    \qquad Q_s=A(I+s v A)^{-1}.
       \quad}                                                       \tag{7}
$$
转置同样成立。这个结论允许 $v,f$ 随图列改变。

确实 $A$ 对称半正定且算子范数至多 $C_0$。精确解
$$
    u_*=(I+s v A)^{-1} f
        = f-s\sqrt v\,(I+s\sqrt v A\sqrt v)^{-1}\sqrt v A f .
$$
将右边中间的预解式用 $[0,C_0]$ 上误差至多 $\delta$ 的多项式逼近，得 $u$。则 $u$ 一致有界，常数可依赖该多项式，因为 $A$ 的各行和一致有界。又 $\|u-u_*\|_2\le C_s\delta\sqrt N$，同样控制 $h_s-f$ 与 $Au-Q_sf$。由 (2) 对 $u$ 的固定倍数版本，$(K_s h_s)/X-Au$ 的平均绝对值趋零。用非负上鞅 $\mathbb E K_s\le G$ 逐项得
$$
        \frac1{NX}\,\mathbb E \|K_s(h_s-f)\|_1
            \le \frac{C_0}{N}\|h_s-f\|_1\le C'_s\delta .
$$
令 $\delta\downarrow0$ 得 (7)。此法不需要对随机有向矩阵求逆。

## 只在原图估计出界

令 $T$ 为底图中准许删除的点集，取 $v$ 支在 $T\cap V$。在初态双份真空中对 $\alpha$ 圈给定[单纯形时间](background.md#只删一个角层)，记 $t_x(\gamma)$ 为其中一圈在 $x$ 占的总时间。定义
$$
      b_T(v)=\frac1X\sum_{x\in V}v_x\,
           \mathbb E^0\sum_{\gamma\not\subset T} t_x(\gamma).        \tag{8}
$$
则直到时刻 $s$ 所删各圈均留在 $T$ 中的概率至少为
$$
                             e^{-2s b_T(v)}.                        \tag{9}
$$

可在初态各点上先赋予每个配对、余量各一段互不重叠的时间，正好分完该点的单位长度。在 $x$ 的单位长度上作独立均匀提议，每单位过程时间强度 $2v_x/X$。已停或提议落在已扣部分时跳过。否则选择对应整圈，落在余量时从余量中均匀选长扣除。保持每个未删配对的原始长度。当前点 $x$ 上还剩总长度 $p_x^2$，归一后选择各段的概率正是单圈取法。只公开被删记录，未被选择的配对和时间按余表条件律更新。等待下一次有效提议的速率只用各点的余长和停止状态，不会额外改变条件律。故所得过程确有 (1) 的法则。给定初表，要求截至 $s$ 没有任何提议落在走出 $T$ 的原始圈上，就足以保证无出界。该概率是 (9) 中先不对总时间取期望的指数。Jensen 即得 (9)。

于是若有 $\sup b_T(v)<\infty$，对任意 $0\le f\le Y$、支在 $\{v=1\}$ 上的任意 $|b|\le Y$，成立
$$
      \boxed{\quad
         G_{-T}(f,f)\ \le\ G(f-b,f-b)+o(NX).
        \quad}                                                      \tag{10}
$$
$G_{-T}$ 为**原图**确定性删去 $T$ 的普通二点矩阵，删去点的系数同时去掉。确实无出界时，由[整数背景下的下界 (1)](background.md#状态和结论)，$K_s(f,f)\ge G_{-T}(f,f)$。对任意固定 $s>0$，该事件的概率一致有正下界，故由 (7)
$$
       G_{-T}(f,f)/X\le f^{\mathsf T} Q_s f+o_s(N).
$$
而由配方
$$
       f^{\mathsf T} Q_s f
       =\min_y\big\{(f-\sqrt v\,y)^{\mathsf T} A(f-\sqrt v\,y)
                                    +s^{-1}\|y\|_2^2\big\}.
$$
取 $y=b$，先送图列再令 $s\to\infty$ 得 (10)。无出界只用于最后从概率收敛读一个确定性上界，未曾将上鞅或行逼近条件化在该事件下证明。

## 临界格点

三维最近邻 XY 在 $\beta_\chi$ 的自由态，取 $V=Q_{LR}$，$L$ 固定，$X=X_R$ 为临界点积盒和，$a\asymp_L X_R/R^3$。在二点无接触的四点 Wick 子列上，(7) 的假设均成立。确实大盒行和及距离至少 $\delta R$ 的点值上界 $C_{\delta,L}a$ 来自[尺度比较](../../infrared/scale.md)。在 $r(B)$ 中距离较小的部分至多 $X_{\lceil\delta R\rceil}/X_R$，先送 $B\to\infty$ 再送 $\delta\downarrow0$ 即得。四点只需一个覆盖 $V$ 的非负光滑窗，因各项初始 $L$ 非负。可在每个尺度先取充分大的有限自由盒，使所用有限多个初始矩和删图二点逼近无限体积值；行和与两点上界仍由全格给出。

若取 $v$ 为球壳内部一片的指标，距允许删除范围的外部至少 $cR$，则 (8) 只需在**初始**双份真空中，这片内按点平均的 $\alpha$ 圈出界时间至多 $C X_R/R^3$。在上述有限逼近上有此界即可得到 (10)，不要求适应性产生的任一有孔图上另有越界估计。这里仍留着该初始出界时间的上界。
