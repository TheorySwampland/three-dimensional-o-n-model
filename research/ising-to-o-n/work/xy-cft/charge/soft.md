# 以非高斯折扣改进一臂和大曲率下的开迹长度

取三维零场最近邻 XY，$\beta=\beta_\chi$，先取全格自由极限。记

$$
 a_R^2=\langle s_0^1 s_{Re_1}^1\rangle,qquad
 X_R=\sum_{|x|_\infty\le R}\langle s_0\cdot s_x\rangle,
 \qquad T_R=\mathcal T_R .
$$

这里 $T_R$ 以半径作下标，$W_R$ 表示立方盒 $Q_R$ 外全固定为零角的原点磁化。假设有[非零全格距极限](../normalization.md)。实际只用 $X_R\asymp R^3a_R^2$、固定比例下 $a_R$ 可比和[体积窗的严格次二次增压](../arm/power.md)式 (2)。这个增压中的固定 $0<\omega<1$ 来自尺度一致的四阶亏损和[任意远腿上的正场折扣](../arm/fold.md)。故条件允许 $\Delta=3/4$，不要求平方泡图比较。

## 一臂与软场

令
$$
 \theta=\frac{1-\omega}{2-\omega},\qquad
 \delta=1-2\theta=\frac{\omega}{2-\omega}>0 .
$$

则在全部尺度有

$$
              \boxed{\quad W_{5R}\le C a_R(1+T_R)^\theta .\quad}   \tag{1}
$$

具体地，在 $Q_{4R}$ 上把外部固定为第一轴方向，等效纵场记为 $v$。内盒的均匀场 $u=(t/a_R)f$，其中 $f=\mathbf1_{Q_R}/|Q_R|$。由 [Ward 及内外环带](../../large-charge/arm.md#优化外场与临界意义)，

$$
 \frac t{a_R} W_{5R}
 \le u^{\mathsf T}m(u+v)
 = u^{\mathsf T} K_{u+v}u+ u^{\mathsf T} K_{u+v}v
 \le u^{\mathsf T}m(u)+6 T_R .
$$

把第一项增边到全格自由态，并写 $P(t)=\log\langle\exp(t X_f/a_R)\rangle$，其中 $X_i=s_i^1$。此项至多 $tP'(t)\le P(2t)\le C t^{2-\omega}$，立方体取边长 $2R+1$ 只改常数。取 $t=(1+T_R)^{1/(2-\omega)}$ 即得 (1)。保留局部场的实际磁化响应很重要，若先用 $K_0$ 的二次估计就只有指数 $1/2$。

取任意铁磁子图，耦合至多 $\beta_\chi$，有两组非负纵场 $u,v$。若 $u$ 所在立方盒边长与 $R$ 同阶且 $0\le u_i\le C_0 t/(R^3 a_R)$，$v$ 与它相隔至少 $6r$，其中 $r\asymp R$，则

$$
        u^{\mathsf T} K_{u+v}v\le u^{\mathsf T}m(v)
                          \le C t(1+T_r)^\theta.                    \tag{2}
$$

后一步把源外盒补齐并向第一轴固定，应用 (1)。若 $v$ 也是同阶同上界的体积场，无需间隔，直接去掉 $u$ 后把 $v$ 放大到均匀场即可得 $u^{\mathsf T}K_{u+v}v\le C t^{2-\omega}$，这里取包含两盒的同阶大盒。

## 尺度一致的屏蔽所需场强

令 $R$ 是标准柱曲率的纪录，即 $T=T_R\ge T_j$ 对 $1\le j\le R$。在长 $2R+2$ 的标准柱上删去两端固定面，记原两端诱导的标签场为 $u,v$，于是 $u^{\mathsf T} K_{u+v}v=T$。取任意非负纵场 $w$，支撑在两端的距离至少为 $cR$ 的中间区域，$c>0$ 固定。则

$$
 0\le T-u^{\mathsf T}K_{u+v+w}v
      \le C a_R (1+T)^\theta\|w\|_1 .                               \tag{3}
$$

确实，给 $v$ 标签加上 $w$，两标签曲率按[相位比较](../../lee/phase/rayleigh.md)不减。交叉项 $u^{\mathsf T}K_{u+v+w}w\le w^{\mathsf T}m(u)$，(1) 在各支撑点同用 $r=\lfloor cR/6\rfloor$。左端用横向核对非负场逐项不增。因而沿假想 $T\to\infty$ 的纪录，削去任意固定比例的直接贯穿都要求

$$
             a_R\|w\|_1\gtrsim T^{1-\theta}
                                  = T^{1/(2-\omega)} .
$$

这允许 $w$ 聚集到少数格点。总量只有 $O(\sqrt T/a_R)$ 的任意中段正场，至多改变直接贯穿的 $O(T^{-\delta/2})$ 比例。

## 双流的短贯穿与逐层削边

取[双流开迹](../../large-charge/ghost.md)，从对齐柱的两份独立流按差方向在各点配对，写 $N$ 为左右贯穿迹数，$L_\gamma(e)$ 为开迹 $\gamma$ 使用普通边 $e$ 的次数。令 $D$ 是中段任意普通边集，距两端至少 $cR$。在上节的纪录尺度上，若 $T\ge1$，则

$$
 \boxed{\quad
 \frac{\mathbb E\sum_{\gamma\ {\rm 贯穿}}\sum_{e\in D} L_\gamma(e)}
      {\mathbb E N}
       \le C |D| a_R^2 T^{-\delta}.
 \quad}                                                             \tag{4}
$$

由所引文 (1)、(2)，$\mathbb E N=2T$，每条边 $ij$ 的全开迹访问总期望为 $2\beta_\chi m_i m_j$，其中 $m_i$ 是两端都固定时的磁化。它们同样至多 $W_{5r}$，取 $r=\lfloor cR/6\rfloor$ 即得。特别取全部中段边，每条贯穿迹按期望计数抽样，其平均中段长度至多 $C X_R T^{-\delta}$。若有一项反向估计，保证这条平均长度在所有大纪录上至少为 $c X_R$，便得到一致热迹。这里只证明了向上的严格幂增益。

另令 $\mathscr E$ 是每一步的一层内边和层间时间边，将耦合按固定表 $0\le\Delta_e\le\beta_\chi$ 减弱，各层重复同一表。以 $J$ 表示新耦合，$t_n(J)$ 为同一截面长度 $n=2\lfloor R/2\rfloor$ 的固定端曲率，$E_q(J)$ 为真实转移扇区能量。由[中段直接切割 (1)、(2)](../../large-charge/mark.md#直接切割)代入 (1) 有

$$
 \sum_{e\in\mathscr E}\Delta_e\le c\frac{R^2} {X_R}T^\delta
   \quad\Longrightarrow\quad
   t_n(J)\ge T/2,\qquad
   R E_q(J)\le C q\quad(1\le q\le\lfloor T\rfloor).                   \tag{5}
$$

这比从零场线性响应得到的允许总量多 $T^\delta$。对所有边同时降温，允许的温度改变量为 $c T^\delta/X_R$。由 (4) 到 (5) 不需要把自由端双流的概率律认同于固定荷的首态律，两者分别使用同一臂界。这里未从无界纪录推出矛盾。
