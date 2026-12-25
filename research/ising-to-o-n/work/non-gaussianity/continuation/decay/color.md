# 用同一张角图的实际停留把二荷必要条件推广到所有分量

**研究推导，待复核。** 固定任意有限整数 $N\ge3$。本页将[单桥方差的四点结论](../energy/window.md)中的 $9/8$ 推广到全部这些 $N$，还同时控制给定平面振幅后的条件方差涨落。所需的方差导数只在二维角图中计算。关键是把同一个条件角图一直用到切开一条桥，按当前表接上三、四荷以后才估计退火矩。

## 有限图上的不等式

取有限零场铁磁单位球面图，度数有界，全部正边强在固定正紧区间。实自旋的前两轴记为 $z_i=s_i^1+\mathrm i s_i^2$，取 $f\ge0$，归一 $\langle |z_f|^2\rangle=1$。写
$$
 \begin{gathered}
 X=\sqrt2\,s_f^1,\qquad d=1-\langle X^4\rangle/3,\qquad
 F_m(i)=\langle z_i^m\bar z_f^m\rangle,\qquad G_i=F_1(i),\quad H_i=F_2(i),\\
 a_i=|z_i|^2,\qquad v(a)=\mathbb E[|z_f|^2\mid a]
                       =\mathbb E[X^2\mid a] .
 \end{gathered}
$$
$\Pi_1$ 表原图的 $f\to f$ 单桥概率律，含两端以及所有真实停留。在任意顶点集 $D$ 上有
$$
 \boxed{\begin{aligned}
  d
    &\lesssim \Pi_1(\text{访问 }D^c)
       +\sum_{i\in D}\big(f_i H_i^{7/6}
                         + F_3(i)^{4/5} F_4(i)^{1/5}\big)\\
    &\lesssim \Pi_1(\text{访问 }D^c)
       +\sum_{i\in D}\big(f_i H_i+ H_i^{11/5} G_i^{-6/5}\big)\\
    &\lesssim \Pi_1(\text{访问 }D^c)
       +\sum_{i\in D}\big(f_i H_i+ H_i^{8/5}\big).
 \end{aligned}}                                                       \tag{1}
$$
零质量端的贡献为零。常数只依赖 $N$ 及给定的度和边强界。这里没有对原图不同点处径向改动的响应定号。

## 在同一张角图读整条路

写 $\rho_q$ 为平方半径表 $q$ 下第一平面平方振幅的分布，$\rho=\rho_{\mathbf1}$。给定 $a$ 后，第一平面为平方半径 $a$ 的零场 XY 模型，角边强为 $J_{ij}\sqrt{a_i a_j}$，各外腿含实际半径。以 $\mu^a_{ff}$ 表该图的**未归一**单桥测度，质量 $v(a)$。所有时间均采用[实际平方半径单位](../../traceaxis/active.md#普通链的绝对时间)，桥经过 $i$ 时从 $a_i$ 扣除停留时间。以 $T(t)$ 记截至 $t$ 的各点时间和，$\zeta$ 为全时长，$T=T(\zeta)$。按[两块卷积 (1)、(2)](../../traceaxis/color.md#一份公共的底层测度)，
$$
    d\rho(a)\,d\mu^a_{ff}(\omega)
       =d\Pi_1(\omega)\,d\rho_{\mathbf1-T}(r),\qquad a=r+T .           \tag{2}
$$
两边合计质量为一，$a$ 的联合边缘有因子 $v(a)$。此式对任意非负端窗都成立，右侧的桥用对应的原图未归一测度。显式地，将 $H_k(q)=Z_k(q)\prod_i q_i^{k/2-1}$ 用于 $k$ 维方向配分，则 $\rho(a)$ 密度正比于 $H_2(a)H_{N-2}(\mathbf1-a)$。乘角桥密度使第一因子变成 $H_2(a-T)$，平移即得 (2)。步权和实际时间微元在各维一致。补块为一维时同样成立。

在给定的角图上，$v$ 随每个平方半径不减，由 XY 余弦 Ginibre 及显式腿权可知。对整条桥有
$$
 \begin{aligned}
 \int \big[v(a)-v(a-T)\big]\,d\rho(a)\,d\mu^a_{ff}
    &=\mathbb E_\rho v^2-\langle X^4\rangle/3
      =d+\operatorname{Var}_\rho(v).
 \end{aligned}                                                       \tag{3}
$$
第二项在原来的同一张角图上续接第二条指定桥，三种同窗实配对等权，再对原振幅分布平均。也可在 (2) 右侧先按 $r$ 平均恢复原图余表的窗方差。这里保留了方差涨落的正费用。

只在 $D$ 内计入沿路的 $v$ 下降，记其积分为
$$
  L_D=\int d\rho(a)\,d\mu^a_{ff}
       \int_0^\zeta \mathbf1_{\{I_t\in D\}}\,
                     \partial_{a_{I_t}}v(a-T(t))\,dt ,
$$
$I_t$ 是当前点。令 $e(a)=\mu^a_{ff}(\text{访问 }D^c)$，则 $0\le e\le v$。由 (2) 有 $\mathbb E e=\Pi_1(\text{访问 }D^c)$。丢掉的下降至多为 $\mathbb E ve$，且
$$
    \mathbb E ve\le\mathbb E e+
           \tfrac12\operatorname{Var}(v)+\tfrac12\mathbb E e^2
        \le\mathbb E e+
           \tfrac12\operatorname{Var}(v)+\tfrac12\mathbb E ve .
$$
因此 $d\le L_D+2\Pi_1(\text{访问 }D^c)$。若还需控制方差，改用
$\mathbb E ve\le(\mathbb E v^3\,\mathbb E e)^{1/2}$，其中 $\mathbb E v^3\le\langle X^6\rangle\le15$，由条件 Jensen 和[同窗高阶质量比](../../plateau/score.md#有限图不等式)。这说明 (1) 的三行对 $d+\operatorname{Var}(v)$ 也成立，只须将出盒概率换成其平方根。特别可取 $D$ 为全图。

## 切成前臂后在当前角图上比较

将 $L_D$ 在 $i\in D$ 的贡献记作 $L_i$。拆开被标记的那段停留，前后时长与原时长及标记位置的换元绝对行列式是一。前臂为 $f\to i$，含末次停留。设 $T'$ 是此前臂的各点总时间，$q=\mathbf1-T'$，$r=a-T'$。在余下的角图上写 $u=r_i$ 及
$$
 \begin{gathered}
 h=\langle z_i\bar z_f\rangle_{2,r},\quad
 H=\langle z_i^2\bar z_f^2\rangle_{2,r},\quad
 K=\langle z_i^3\bar z_f^3\rangle_{2,r},\quad
 B=\langle z_i^2\bar z_f^2 |z_f|^2\rangle_{2,r}.
 \end{gathered}
$$
后臂的质量是 $h$。对前臂用 (2)，记
$d\Lambda_i=d\mu_{fi}(\omega')\,d\rho_q(r)$，其中 $\mu_{fi}$ 在原图。于是
$$
    L_i=\int h\partial_{r_i}v(r)\,d\Lambda_i
        \lesssim \int\left(f_i h^2/u+hH/u^2\right)d\Lambda_i .        \tag{4}
$$

说明 (4) 中导数估计在二维的适用性。$X_j=\sqrt2s_j^1,Y_j=\sqrt2s_j^2$ 在此取角图实际半径。给定 $X_j^2$ 表，两个符号图分别为铁磁 Ising。振幅表相对乘积先验的密度是两个 Ising 配分之积，因 Griffiths 不等式满足 FKG 格条件。沿 $X^2$ 增的方向，所有 $X$ 的实偶词条件均值不减，$Y$ 的不增。由此 $\operatorname{Cov}(X_f^2,X_i X_j)\ge0$，$\operatorname{Cov}(X_f^2,Y_i Y_j)\le0$。两者之差为 $\langle z_i z_j\bar z_f^2\rangle_{2,r}$。对 $i$ 的任一邻点 $j$，由[实标签移动](../../twoplane/current.md#移动单个实标签)的论证有
$$
       \langle z_i z_j\bar z_f^2\rangle_{2,r}\lesssim H/u .
$$
具体用实色正表 $2\langle X_iY_j X_fY_f\rangle$，固定各点各轴绝对值。给第二轴移动外腿，从 $j$ 到 $i$ 的符号矩至少乘 $\tanh(J_{ij}|s_i^2 s_j^2|)\gtrsim |s_i^2 s_j^2|$，计入显式腿即至少乘 $c(s_i^2)^2$。旧表给定全部实色边重数时，额外平方的均值至少为 $u/(2+d_i)$，其中 $d_i$ 是含外腿的总次数。由给定绝对值和各边各色奇偶的条件 Poisson 界，$d_i$ 均值统一有界。此处下界用的是原始正边强 $J_{ij}$，允许角耦合任意接近零。再按[径向导数 (2)](../../slow/variation.md#径向导数)逐邻边求导，得 $|\partial_{r_i}v|\lesssim f_i h/u+H/u^2$，如 (4)。

在这一张 XY 图上直接用[单点的双角比较](../energy/window.md#单点上的两个不同阶荷)中**给定振幅**的部分，
$$
   h^4/u\le B,\qquad
   hH/u^2\lesssim (H/u^2)^{2/5}(B/u^2)^{2/5}K^{1/5}.                 \tag{5}
$$
确实 $h^4\le u H v(r)$，$H^2 h\lesssim u K v(r)$，$H v(r)\le B$。前两式将 $z_i\bar z_f$ 分别与自身及自身的平方用双角余弦比较，末式用余弦 Ginibre。将 $hH$ 的两个上界 $H^{5/4}(u v)^{1/4}$ 和 $C u K v/H$ 按 $4/5,1/5$ 插值即得。零值单独处理。这里并未要求 $r$ 在 $\rho_q$ 下满足格条件。

## 在重新平均之前保留逆幂

设 $P$ 是角图上带非负系数的平衡复荷表，含有 $i$ 处至少 $k$ 根额外同号腿，其余腿也可碰到 $i$。记 $\widehat P(r)$ 为该表的角期望。则
$$
     \int u^{-k}\widehat P(r)\,d\rho_q(r)
          \lesssim_k q_i^{-k}\langle P\rangle_{N,q}.                 \tag{6}
$$
这里 $\langle P\rangle_{N,q}$ 读 $N$ 维图的相同平面外腿。固定其它点的平方振幅后，以 $s=u/q_i$ 为变量，给 $r$ 的密度乘 $\widehat P(r)$。其中二维原配分抵消，所留未归一角表是 $u^k$ 乘非负系数幂级数。事实上将正反角边作定向展开，平衡要求 $i$ 处的正负半腿总数相等，所以各自至少为 $k$。每半腿贡献 $\sqrt u$。其它因子为 $\operatorname{Beta}(1,(N-2)/2)$ 密度及补块配分，后者随 $s$ 变化至多固定倍数，因为只变动一颗星的有界作用。因此对每项 $u^{k+j}$，两积分之比至多
$$
     C q_i^{-k}
       \frac{\mathrm B(1+j,(N-2)/2)}{\mathrm B(1+j+k,(N-2)/2)}
                  \lesssim_k q_i^{-k}
                         \qquad(j\ge0).
$$
求和并积分其它点即得 (6)。这一估计没有以物理余量 $q_i$ 直接下控角余量 $u$。

由 (6) 及[原图接回外腿的估计 (5)](../energy/window.md#在实际停留时间内切开)，
$$
 \begin{aligned}
    \int h/u\,d\Lambda_i&\lesssim F_2(i),&
    \int (H+B)/u^2\,d\Lambda_i&\lesssim F_3(i),&
    \int K\,d\Lambda_i&\lesssim F_4(i).
 \end{aligned}                                                       \tag{7}
$$
为说明最后这一层的分量范围，(6) 分别取 $k=1,2,0$，此后只剩物理前臂和其余图上的正荷矩。把前臂在 $i$ 的端腿也置正号，在 $f$ 的端腿置负号，保留指定配对再放开。原图的 $q_i^{-k}$ 在该指定配对下由剩余的至少 $k$ 次接合和空余形状 $N/2$ 控制，条件逆矩至多为总次数加一的固定次幂。以[平衡表的局部边重数界](../../replica/through.md#两处剩余半径也可除去)吸收后即得相应 $F_m$。$B$ 所留的多余 $z_f$ 与真空[抽对](../../../large-charge/labelexchange.md#多标签交换)给一份原窗方差。全过程对 $N\ge3$ 成立。

在 (4) 中代入 (5)，在整个 $\Lambda_i$ 上用 Hölder 及 (7)，注意 $u\le1$，得
$$
     L_i\lesssim
          f_i F_2(i)^{2/3} F_3(i)^{1/3}+F_3(i)^{4/5}F_4(i)^{1/5}.
$$
最后在原图上用[同号偏导负相关](../../reconnect/pin.md#钉点后的同号源)给 $F_m(i)/m!$ 的对数凹性，故 $H_i\le2 G_i^2$，$F_3(i)\lesssim H_i^2/G_i$，$F_4(i)\lesssim H_i^3/G_i^2$，$G_i\le1$。这就证明 (1)。

## 临界后果

在[周期磁化率阈值、选态和场单位](../energy/README.md#模型和极限)下，$b_R^2=\nu(z_0^2\bar z_{R e_1}^2)$，$p=\limsup_R\log_R(R^3b_R)$。W 表该场的所有标度子列极限四点均满足 Wick 式。对每个 $3\le N<\infty$，
$$
   \boxed{\qquad
      \neg\mathrm W\quad\Longrightarrow\quad
      \limsup_{R\to\infty}R^{15/8}b_R>0
               \quad\Longrightarrow\quad p\ge 9/8 .
             \qquad}                                                \tag{8}
$$
具体地，固定 $3/2<\rho<3$，$B_R=\max_{1\le l\le R}(l/R)^\rho b_l$。若某列有 $R^3 B_R^{8/5}\to0$，则该列所有标度子列的四点满足 Wick 式。按[原证明 (6)](../energy/window.md#对全部磁标度极限的限制)对固定倍率盒窗归一并在更大固定倍数盒内计费，$H_i\lesssim B_R$，$\sum f_i H_i\lesssim\sqrt{B_R}$。先在每个 $R$ 取周期极限，再沿该列取极限，最后令大盒倍率趋于无穷。因 (2) 给出原图桥边缘，[六面出盒](../energy/cost.md#整条路径上的依概率估计)仍直接适用。盒窗亏损趋零，由[混色绝对值 (10)](../ising/other.md#不要求牛顿近似时的转化)即得所述四点结论。取 $\rho>15/8$，若 $R^{15/8} b_R\to0$，对包络分成有界和发散的 $l$ 两段便得 $R^{15/8}B_R\to0$，证明 (8)。

若 $p<9/8$，则任意固定非负非零光滑体窗或盒窗在实方差归一后有
$$
   \limsup_{\rm vol}\big[d_R+\operatorname{Var}(v_R)\big]
          \lesssim_\epsilon R^{-(9-8p)/5+\epsilon}
                      \qquad(\epsilon>0).                            \tag{9}
$$
取 (1) 的方差版，先对固定盒 $D$ 送热力学极限，后令盒穷竭，出盒概率的平方根也消失。其余无限态的正项按[远壳求和 (8)](../energy/window.md#幂次版本)原样计算。这里 $v_R$ 的方差在有限周期图上计算，无须识别无限体积后的条件期望。以上没有证明 (8) 右端成立，也没有从角图方差的下降推出一般 $N$ 的物理余图方差沿每条路的总变差估计。
