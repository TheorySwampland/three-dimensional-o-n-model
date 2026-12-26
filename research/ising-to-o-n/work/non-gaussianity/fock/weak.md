# 双弱端真桥上自配改变的两项卷积

**研究推导，待复核。** 在[沿桥总变差](variation.md)的有限铁磁球面图上，$N=3,4$，零场，初始单位半径，各点入射边强度和有界。实轴二点 $V$ 使用 $\sqrt2$ 规范。保留总变差以后的弱端 $u$ 可为任意非负窗。先将它的一根腿留到最后，再在真实配对表中把含它的桥分入补块。

## 有限图

给非负窗 $w,u,f$，置
$$
    M=V(f,f),\quad a=V(w,f),\quad b=V(u,f),\quad
    W_i=V(w,i),\quad U_i=V(u,i),\quad F_i=V(f,i).
$$
沿普通桥的当前表读 $P_t=V_t(f,f)$。以 $B_E$ 记只计活动点落在集合 $E$ 时的总变差，即对这些实际时刻积分 $|dP_t|$。有
$$
 \boxed{\quad
     \int V_*(u,f)\,B_E\,d\mu_{wf}
       \lesssim M^{2/5}
         \left[b\sum_{i\in E}W_i F_i^{11/5}
                +M\sum_{i\in E}W_i U_i F_i^{6/5}\right].
       \quad}                                                       \tag{1}
$$
所有轨迹质量未归一。令 $\zeta_E$ 为首次出 $E$ 与寿命的较早者，$P$ 在此连续。由[连续有限变差与预测](reserve.md#连续有限变差与预测)，对任何 $\eta>0$ 有
$$
 \boxed{\quad
   \eta^2\mu_{wu}\!\left\{\sup_{t\le\zeta_E}|P_t-P_0|\ge\eta\right\}
      \lesssim \eta a b+ M^{2/5}
         \left[b\sum_{i\in E}W_i F_i^{11/5}
                +M\sum_{i\in E}W_i U_i F_i^{6/5}\right].
     \quad}                                                         \tag{2}
$$
确实只在成功、出盒或寿命的最早一个时刻停下。[换端 (6)](reserve.md#换端以前保留第二根真桥)中的变差便可用 $B_E$。交换原起终窗后也能使用对应的有向前缀结论。

### 将弱端保留在两种荷表中

按[实际切口 (3)–(4)](variation.md#在实际时刻切开)，在初始平方振幅的角块中记
$$
  C_m=\widehat{z_i^m\bar z_f^m},\qquad L=\widehat{z_u\bar z_f},
         \qquad D=\widehat{|z_f|^2},\qquad
         S=\widehat{z_i z_u\bar z_f^2}.
$$
$z$ 用未乘 $\sqrt2$ 的两轴复坐标，帽号保留实际半径。所求左边至多为 $C\sum_{i\in E} W_i\,\mathbb E[C_2 S]$。切口论证允许 $u$ 为窗，因为只在 $i$ 处升降半径，窗端可以逐项求和。由圆周同号腿比较 $S\le2 C_1 L$，而[三荷与中性窗对 (7)](variation.md#同一负源的三荷和四荷)给出 $C_2 C_1^5\le2 C_3 D^2$。故
$$
        \mathbb E[C_2 S]\lesssim
            \big(\mathbb E[C_2 L]\big)^{4/5}
            \big(\mathbb E[C_3 L D^2]\big)^{1/5}.                     \tag{3}
$$

对固定整数 $m\ge1,n\ge0$ 有
$$
       \mathbb E[C_m L D^n]
          \lesssim_{m,n}
              F_i^{m} b M^n + F_i^{m-1} U_i M^{n+1}.                \tag{4}
$$
在角图用 Ginibre 将 $C_m,L$ 合成二者对应单项式实部乘积的一份期望。余下的 $D^n$ 也放入同一份期望，因为这些实部及 $|z_f|^2$ 都是余弦字符的非负组合，乘积保持此性。对振幅平均后，得到以下两个真实球面矩的半和：
$$
   \langle z_i^m z_u\bar z_f^{m+1}|z_f|^{2n}\rangle,\qquad
   \langle z_i^m\bar z_u\bar z_f^{m-1}|z_f|^{2n}\rangle .
$$
第一项直接由[同一负源的逐腿比较](../traceaxis/exchange.md#全部负腿取真实终点窗)付 (4) 首项。

在第二个矩中指定 $\bar z_u$ 的搭档。将这条指定桥换成补块的单实轴并按 $\sqrt2$ 规范读取，余桥在二维角块读取。按[两块共同扣量](../traceaxis/color.md#一份公共的底层测度)，这保留指定配法的质量。对余下同类标签的配法全求和，补块二点相对于平面平方振幅递减，余下整张角表的均值递增。用[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)，即可分别取初始平均。若 $\bar z_u$ 的搭档是 $z_i$，额外给 $U_i$，其余负腿全是 $f$，真实平均至多为常数倍的 $F_i^{m-1}M^{n+1}$。搭档为 $z_f$ 时给 $b$，其余至多付 $C_{m,n} F_i^m M^n$。这证明 (4)，包括补块只有一个实轴的情形。将 $(m,n)=(2,0),(3,2)$ 代回 (3)，提出公共因子 $F_i b+U_i M$，即得 (1)。

## 真端远离一座内盒

以下在三维最近邻，固定 $N=3,4$，用偶周期磁化率端点的周期热力学极限。先取热力学上极限，$G=V$ 取相应极限核。记
$$
    a_l=l^{-3}\sum_{i\in Q_l}G(0,i),\qquad
      x=\limsup_l\log_l(l^3 a_l),\qquad
                        \lambda=3-x .
$$
仍用最大模。取格点端 $w,u$，盒心 $o$，盒半径 $D$，$f$ 支于 $o+Q_D$ 且 $0\le f_i\lesssim D^{-3}/\sqrt{a_D}$。将距离下截到一，写
$$
    d=1\vee|w-u|,\qquad
       r=\min(|w-o|,|u-o|)\ge 4D.
$$
所有距离限在 $R$ 的任意预定多项式内。对 $0<\eta\le1$ 及任意固定 $L>0$，有
$$
 \boxed{\quad
   \mu_{wu}\!\left\{\sup_t|V_t(f,f)-V(f,f)|\ge\eta\right\}
       \lesssim_* \eta^{-2} a_d
              \begin{cases}
                   (a_r/a_D)^{3/5}, &x=9/8,\\
                   r^{\,3-11\lambda/5}a_D^{-3/5},
                                          &9/8\le x<18/11
              \end{cases}
          +O(R^{-L}).
       \quad}                                                       \tag{5}
$$
$\lesssim_*$ 只损任给小幂 $R^\epsilon$。当 $G(w,u)\asymp a_d$，例如端距是宽二荷纪录，右边可除去 $a_d$ 转为概率，末项的 $L$ 预先增大。若 $x=9/8$，$r\ge R^\delta,\ D\le r^{1-\delta}$，$0<\delta<1$ 固定，则对固定 $\eta$ 概率以幂下降。一般 $9/8\le x<18/11$ 时可用 $a_D\gtrsim D^{-2}$；若 $r\ge R^\delta$ 且 $D\le r^\gamma$，其中 $0\le\gamma<(11\lambda-15)/6$，仍有严格幂次。这里的 $\eta$ 用 $D$ 盒自身的方差单位。

### 两项的位置和

取 $E$ 为以 $o$ 为心、半径为 $R$ 足够大固定幂的盒。桥出盒的未归一质量由[六面反射](../twoplane/cut.md#总代价)至多 $O(R^{-L})$，故只需用 (2)。固定格点端和盒的情形，所有位置和有限，可先用热力学极限的稳定二点。对 $v=w,u$，$r_v=|v-o|$，有[两个尺度的比较](../returnpath/pair.md#两个尺度的比较)
$$
 \begin{gathered}
     G(v,f)\lesssim a_{r_v}/\sqrt{a_D},\qquad
     G(w,f)G(u,f)\lesssim a_d\,a_r/a_D,\qquad M\lesssim1 .
 \end{gathered}
$$
第二式因为 $\max(r_w,r_u)\ge d/2$。按 $D$ 及其二倍、四倍等半径分壳，以 $l=D$ 包含整个近盒。每档 $F_i\lesssim a_l/\sqrt{a_D}$，每个端 $v$ 在档内的普通二点和至多 $C l^3 a_l$；后一项用邻近时的全盒和及较远时的轴值上界。又 $W_i U_i\lesssim a_d(W_i+U_i)$，因两距离至少一条大于等于 $d/2$。

先看第二项。每档有
$$
           \sum_{i\ {\rm 在本档}} W_i U_i F_i^{6/5}
                \ \lesssim\ a_d l^3 a_l^{8/5}
                                     (a_l/a_D)^{3/5}
                            \min\{1,C a_r/a_l\}.
$$
这里 $l\ll r$ 时两端都远，每一项的 $W_iU_i$ 可用 $C a_d a_r$。第一项 $b\sum W_i F_i^{11/5}$ 每档也受同一式控制，因为 $b F_i\lesssim a_{r_u}a_l/a_D$，可用 $a_l\lesssim a_D$；当 $r_u\ge d/2$ 就用 $b F_i\lesssim a_d$，其余情形 $r_w\ge d/2$，需把 $W_i$ 和 $b F_i$ 一同计费。

为列明后一种情形，若 $r_w\ge d/2$ 且 $l\le r_w/4$，则 $W_i\lesssim a_d$，$b F_i\lesssim a_l$，在 $l\ll r$ 时还可改用 $b F_i\lesssim a_r$。若 $l>r_w/4$，有 $a_l\lesssim a_d$，仍用 $b F_i\lesssim a_d$ 和 $W_i$ 的档内和。以上足以给出相同档界。

当 $x=9/8$ 时 $l^3a_l^{8/5}\lesssim_*1$，在 $l\le r$ 和 $l>r$ 分别用两种界，就得到 (5) 第一行。一般取 $a_l\lesssim_*l^{-\lambda}$。在 $l\ge r$ 时，直接用 $l^3a_l^{11/5}\lesssim_* l^{3-11\lambda/5}$。在 $l<r$ 时，先用 $l^3a_l^{8/5}\lesssim_* r^{3-8\lambda/5}$，再用 $a_l^{3/5}\min(1,C a_r/a_l)\lesssim a_r^{3/5}$。合计二进档即得 (5) 第二行。
