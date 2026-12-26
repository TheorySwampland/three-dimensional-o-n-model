# 换端后的方差变化只付两枚窗的磁范数

**研究推导，待复核。** [任意磁窗的终端试验](target.md)在三分量起可以去掉响应比的对数，方差门槛的幂也可接近二。所需的两端任意弱的[全程指数尾](balance.md)使用两根空轴。先把探针方差和终窗方差都保持有界，只在检测到方差变化以后才截断末图。在终窗方差升到下一档时重新启动。每档的成本按另一个终端的真桥概率计算，因此可直接相加。

## 结论

取任意有限零场铁磁球面图，整数 $N\ge3$，允许任意平方半径。单色取 $\sqrt2s^1$，外腿含实际半径，$V_t$ 表沿普通桥的当前二点。设 $w,u,f$ 为非负窗，$\mu_{w,u}$ 是未归一普通桥，写
$$
      h=V_0(w,f),\quad d=\sqrt{V_0(u,u)},\qquad P_t=V_t(f,f).
$$
若 $P_0\le K$，$K\ge1$，则任给 $0<\eta\le1$ 与 $\epsilon>0$ 有
$$
  \boxed{\quad
    \mu_{w,u}\{\sup_t|P_t-P_0|\ge\eta\}
                      \le C_{K,\epsilon}\eta^{-2-\epsilon} h d .
         \quad}                                                       \tag{1}
$$
上确界包括末图，$w,u$ 的响应比不受限制。[换回真实终点](target.md#结论)得到的停时和时间积分界及[方差改变后的入步估计](distance.md#改变后的入步)中，右侧的 $d\sqrt L$ 相应可换成 $C_{K,\epsilon}\eta^{-2-\epsilon}d$。例如沿归一 $w\to f$ 桥，$h>0$，从 $|P_t-P_0|$ 首达 $\eta$ 的时刻 $\tau$ 开始，对任一真实停时 $s\ge\tau$，在尚未读完的部分，
$$
       \mathbb E_{wf}\left[
         \mathbf1_{\{s<\zeta\}}\frac{V_s(I_s,u)}{V_s(I_s,f)}\right]
                     \le C_{K,\epsilon}\eta^{-2-\epsilon}d.
                                                                    \tag{2}
$$
$I_s$ 为活动点，$\zeta$ 为寿命。

## 两窗均有界时

先取 $V_0(u,u)\le1$。证明下式，不限制触线以前的终窗方差，只在触线处检查，
$$
       \mu_{w,u}\{\tau\le\zeta,\ V_\tau(u,u)\le2\}
                            \lesssim_{K,\epsilon}\eta^{-2-\epsilon} h .
                                                                    \tag{3}
$$
$\tau$ 是首达 $\eta$，未达置无穷。证明可只看有限连通正半径图。一般在每个起始端所处的连通分量内读取，分量外的方差不变，最后对各起端按权相加。零半径点直接删去。

以星号为末图，令 $Z(b)=\langle e^{X_b}\rangle$，$X$ 是同一实色，$R_b=Z_*(b)/Z(b)$。按[两场比较 (7)](target.md#终窗的弱场)与[弱端指数矩 (2)](orbit.md#有横向平面的有限图)，对 $0<t,s\le1$ 有
$$
   \int\big|\sqrt{R_{tu+sf}}-\sqrt{R_{-tu}}\big|^2\,d\mu_{w,u}
                                             \lesssim(s/t)h .
                                                                    \tag{4}
$$
右边只需 $K_{-tu}(w,f)\lesssim h$，由纵场反号与所引指数矩得到。

取 $M\ge 2K+4$，先在 $B=\{P_*+V_*(u,u)\le M\}$ 上比较。令
$$
  D(x,y)= Z_*((xu+yf)/\sqrt M)\,Z(-xu/\sqrt M)
           -Z((xu+yf)/\sqrt M)\,Z_*(-xu/\sqrt M).
$$
在 $B$ 上，复变量 $|x|,|y|\le1$ 时 $D$ 有绝对上界。各配分的绝对值按实部的配分及单窗根乘积控制即可。$x^0y^2$ 的系数恰是 $(P_*-P_0)/(2M)$。取固定整数 $n\ge3$，以 $a,2a,\ldots,(n+1)a$ 为两个变量各自的插值节点，$(n+1)a\le1/2$。用张量积 Lagrange 公式取这个系数，权的绝对值和至多 $C_n/a^2$，误差至多 $C_n a^{n-1}$。确实分别次数不超过 $n$ 的项都精确，其余项在这些点的和由 Cauchy 系数界上控为 $C_n a^{n+1}$。

取 $a=c_n(\eta/M)^{1/(n-1)}$，$c_n$ 充分小。于 $B$ 且 $|P_*-P_0|\ge\eta/2$，至少有一对节点使 $|D(x,y)|\gtrsim_n a^2 |P_*-P_0|/M$。此处各配分都在两个绝对正常数之间，故可用 (4) 估计 $D$ 的平方积分，$t=x/\sqrt M,s=y/\sqrt M$ 的比值只依赖 $n$ 的上界。于是
$$
 \int_B |P_*-P_0|\mathbf1_{\{|P_*-P_0|\ge\eta/2\}}\,d\mu_{w,u}
             \lesssim_n h\, M^{2+4/(n-1)}\eta^{-1-4/(n-1)} .
                                                                    \tag{5}
$$

现在只在 (3) 左侧的成功前缀上使用末图，记成功质量为 $m$。该处 $P_\tau\le K+1,\ V_\tau(u,u)\le2$，故给定成功资料，按[两弱端末图尾界](orbit.md#有横向平面的有限图)，
$$
       \mathbb E[|P_*-P_0|\mathbf1_{B^c}\mid\mathcal H_\tau]
                                               \lesssim_K e^{-c_K M}.
$$
已终止时也成立。取 $M=C_K(1+\log(1/\eta))$，使该量至多 $\eta/4$。另一方面由[停时两次换端](target.md#任意时刻)，未终止时
$$
 |P_\tau-\mathbb E[P_*\mid\mathcal H_\tau]|
        \le B_\tau+2\sqrt{(K+1)B_\tau},\qquad
 B_\tau=\frac{V_\tau(I_\tau,f)V_\tau(u,f)}{V_\tau(I_\tau,u)} .
$$
已终止置 $B_\tau=0$。在成功部分积分 $B_\tau$ 至多付 $C_K h$，因为改用 $f$ 末端以后只需 $V_\tau(u,f)\le\sqrt{2(K+1)}$。结合 (5)，
$$
 \eta m\le \tfrac34\eta m+
       C_{K,n}\left(
           h M^{2+4/(n-1)}\eta^{-1-4/(n-1)}+\sqrt{m h}\right).
$$
取 $n$ 使 $4/(n-1)<\epsilon$，吸收对数幂，即得 (3)。关键是 $B^c$ 的条件尾只乘 $m$，未乘原桥总质量。

## 按终窗方差重启

以 $u/d$ 代 $u$，下文取 $d=1$。令 $U_t=V_t(u,u)$，$t_0=0$，$t_j$ 为 $U_t$ 首次达到 $2^j$ 的时刻，$j\ge1$。若 $\tau\le\zeta$，则总有某个 $t_j<\tau$，在此后到 $t_{j+1}\wedge\tau$ 之间，$P_t$ 相对 $P_{t_j}$ 改变了至少
$$
                       \eta_j=\eta/(4(j+1)^2) .
$$
确实 $P,U$ 沿实际时间连续，且 $\sum_j\eta_j<\eta$。在有限图上只有有限多个非空档。

在 $t_j<\tau,\ t_j<\zeta$ 上，按当时图及活动点取 $2^{-j/2}u$ 作终窗，应用 (3)，初始 $P$ 的上限用 $K+1$。到下一档以前触及 $\eta_j$ 时新终窗自配至多二。恢复 $u$ 的单位后，(3) 的 $h$ 此时为 $V_{t_j}(I_{t_j},f)$。把它乘回裸前缀即为 $w\to f$ 的真桥质量，首档直接用 (3)。所以
$$
   \mu_{w,u}\{\tau\le\zeta\}
        \lesssim_{K,\epsilon} h\sum_{j\ge0}
            2^{j/2}\eta_j^{-2-\epsilon}\Pr_{wf}\{\sup_t U_t\ge2^j\}.
$$
由[全程指数尾 (2)](balance.md#结论)直接求和即得 (1)。初始 $d=0$ 则 $w\to u$ 质量为零。所有证明只在一张有限图上读停时，未要求极限中的换端比有界。
