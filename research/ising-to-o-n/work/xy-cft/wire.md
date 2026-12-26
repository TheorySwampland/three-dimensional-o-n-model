# 两张硬壳之间的每一荷与带荷预测的高水平

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$。假设非零全格距磁极限、分离磁核共形、[自由环正场压强 (1)](winding/replace.md)。令 $L=L_k$ 为磁场径向空间中第 $k$ 荷谱底，$k\ge1$ 固定。

## 两张角表的共同转角

把 $Q_r$ 全部锁成一个自由角 $\theta$，$\partial Q_s$ 全部锁成零角。记
$$
       W_k(r,s)=\langle e^{\mathrm i k\theta}\rangle ,
                          \qquad 1\le r<s.
$$
则
$$
        0\le W_k(r,s)\le C_{k,\eta}(r/s)^{L-\eta}
                         \qquad(\eta>0).                            \tag{1}
$$
令 $F$ 是 $Q_r$ 内任意有界读数，满足 $F(e^{\mathrm i u}z)=e^{\mathrm i k u}F(z)$。对**任意**固定外壳角表 $\xi$，有
$$
       \left|E[F\mid\partial Q_s=\xi]\right|
               \le W_k(r,s)\ E[|F|\mid\partial Q_s=\xi].           \tag{2}
$$

事实上再给定 $Q_r$ 内自旋的共同旋转轨道，只剩一个共同转角。相对于选定代表，在所有伸出 $Q_r$ 的边上只有固定角偏移。外壳角也只给偏移。对该共同转角的第 $k$ 阶 Fourier 系数用[任意角度与全对齐比较](../ising-ii/annulus/twist.md#任意角度与全对齐比较)，去掉全部偏移后恰为 $W_k(r,s)$，即得 (2)。还可在 $Q_r$ 内换成任何共同旋转不变的先验。非负性由去相位后的正展开。特别地，中间再放一层，先给定 $\partial Q_l$ 预测内端谐波，再对这份预测用 (2)，得
$$
           W_k(r,s)\le W_k(r,l) W_k(l,s)\qquad(r<l<s).              \tag{3}
$$

## 各换一端

令 $a_r^2=E[z_0\bar z_{re_1}]$。当 $s\ge128r$，
$$
      W_k(r,s)\le
       \frac{C_k}{(r^3a_r)^k(s^3 a_s)^k}
           \sum_{\substack{u_i\in Q_{16r}\\
                     v_i\in Q_{2s}\setminus Q_{\lfloor s/2\rfloor}}}
                   C\left(\sum_i u_i-\sum_i v_i\right) .             \tag{4}
$$
先锁住 $Q_r$，按[外壳的多座硬盒](winding/crown.md#从一座硬盒到同一外壳上的多座硬盒)把外壳换成 $k$ 枚负腿。该证明只用到十倍小盒内图完整。可先给 $Q_r$ 内任意大的铁磁星形边，$k$ 根明腿仍放在原点，最后送锁定极限。[环内换一次 (4)–(7)](winding/replace.md#环内换一次)允许这种外图。所得右侧是 $Q_r$ 的角的 $k$ 次谐波对 $k$ 枚普通负腿。整体转角积分后等于将 $Q_r$ 全正钉住的负荷矩。用[内端替换 (2)](winding/replace.md#结论)去掉这个端，再补回全格，得到 (4)。

取固定大整数 $M$ 及 $s=Mr$，先送 $r\to\infty$。按全格距收敛，(4) 右侧趋于两个固定形状纯荷磁窗的配对乘以 $C_k$。各窗按自身半径作磁归一化，盒指标可由光滑窗逼近，误差由二点可积性和复 Wick 控制。内端取径向截面 $32r$，外端取 $s/3$，各自换成单位球坐标，两端态的径向范数都至多为其普通二阶范数，后者与 $M$ 无关。在两截面之间只传播第 $k$ 荷，故
$$
                 \limsup_{r\to\infty} W_k(r,Mr)
                       \le C'_k(96/M)^L .
$$
取 $M$ 足够大使上界小于 $M^{-L+\eta}$。在半径超过某个常数后可用 (3) 逐个 $M$ 倍率相乘，末段只用一。起始有限段也只损失常数。这证明 (1)。

## 预测的有效次数

再假设[标准柱曲率 H](../os/vector/twist.md)一致有界。令 $\nu=4\gamma>2$ 如[小接线](smoothing/pin.md)。若 $Z$ 为支于 $Q_r$ 的有界第 $k$ 荷，记
$$
 P_s(Z)=E[Z\mid\partial Q_s],\qquad
 m_s(Z)=E_{Q_{4s}}^{\rm free}|P_s(Z)| \quad(s\ge r).
$$
这里 $m_s$ 带观测量参数，区别于全正边界的中心谐波。取 $\pi$ 为全格自由态或包含 $Q_{4s}$ 的自由盒，$D$ 为 $\partial Q_s$ 可测事件。对 $r\le t\le s/256$ 有
$$
 E_\pi[|P_s(Z)|\mathbf 1_D]\le
       C W_k(t,s)m_t(Z)\big[\pi(D)+(t/s)^\nu\big].                  \tag{5}
$$
事实上先用 (2) 作用在 $P_t(Z)$ 得
$|P_s(Z)|\le W_k(t,s)E[|P_t(Z)|\mid\partial Q_s]$。其后完全同[一枚壳上的高水平 (1)](screen/low.md#一枚壳上的高水平)，切掉 $Q_{4t}$ 的出边，再用四臂比较换回外端。

设 $Z_n$ 支于 $Q_{o(n)}$，每件读数有界，无需上界一致。设对每个固定的 $0<u\le1$ 有
$$
          \limsup_n m_{\lfloor un\rfloor}(Z_n)\le C_0 u^{-p},
                    \qquad L\le p<L+\nu/2.                         \tag{6}
$$
取 $0<\eta<L$ 使 $b=\nu/(p-L+\eta)>2$。对 $s=\lfloor un\rfloor$，$M\ge M_0$ 有
$$
 \begin{aligned}
  \limsup_n\pi\{|P_s(Z_n)|>M u^{-p}\}&\le C M^{-b},\\
  \limsup_n E_\pi[|P_s(Z_n)|\mathbf 1_{\{|P_s(Z_n)|>M u^{-p}\}}]
                     &\le C u^{-p} M^{1-b}.                        \tag{7}
 \end{aligned}
$$
在 (5) 取 $t=\lfloor\lambda u n\rfloor$，$\lambda=(C_1/M)^{1/(p-L+\eta)}$。由 (1)(6)，$C_1$ 足够大时对固定 $M,u$ 及充分大的 $n$，$\pi(D)$ 的系数至多为 $M u^{-p}/2$。用左侧吸收即得两式。超出单位半径的每个固定 $u$ 也有同样结论，允许常数依赖 $u$。上极限均在固定阈值取，(7) 本身不控制原格二阶尾。

特别地，若对每个 $s$ 的这些带荷预测在极限磁窗上取条件均值，则所得读数在普通二阶空间中有 $C u^{-p}$ 上界。原因是只须对固定截断用第一行积分，送极限后才放开截断。相比[不区别荷的次数条件](screen/low.md)，这里支付的次数为相对于本荷谱底的差。
