# 两份真实镜面根的相遇与单对重叠的质量分布

**研究稿，待复核。** 三维零场最近邻 XY，自由态，$\beta=\beta_\chi$。假定按方差归一的磁场每个标度子列极限的四点均满足 Wick 分解，简称 W。每次先固定位置和尺度，再取关于格点镜面对称的自由盒穷竭。下面以相对链接注明的格点研究稿为输入。

## 结论

按[单对重叠](rootbubble.md)取两份**独立**折叠真空及其单纯形份额。镜面为 $x_1=0$，$a=ne_1$，两份分别按 $\Lambda_a,\widetilde\Lambda_a$ 偏置，在各自样本内按 $L_p(a),\widetilde L_q(a)$ 的份额选出触面迹 $P,Q$。结果仍相互独立，记为 $\Pr_{**}$。距离用最大范数，$Q_r$ 表半径 $r$ 的闭立方体。写
$$
 G(x)=\langle s_0\cdot s_x\rangle,\quad g(r)=G(re_1),\quad
 X_r=\sum_{Q_r}G,\quad A_r=X_r/r^3,\quad
 D_r=r^3 A_r^2,\quad \mathcal B_r=\sum_{Q_r}G^2 .
$$
无须任何荷二下界，也无须 $g(2n)\gtrsim A_n$。有
$$
 \boxed{\qquad
 \sum_{x\in a+Q_{\lfloor n^{1/20}\rfloor}} L_P(x)\widetilde L_Q(x)
                       \longrightarrow\infty
             \quad\text{依概率，沿所有 } n\to\infty .
 \qquad}                                                         \tag{1}
$$
确切地，对任意固定门槛，低尾概率的自由盒上极限趋零。两份可用不同镜面距离，根平移至同一点，取 $n$ 为较小距离。同一结论适用于两份独立的无限根，每份由两个独立单端律 $q$ 作和方向重配，此时两条根分支的总份额代替一条触面迹。无限根的共同份额和几乎处处无穷。

回到**未偏置**的两份真空。在 $W_n=ne_1+Q_{\lfloor n/8\rfloor}$ 中令
$Z_{pq}=\sum_{x\in W_n}L_p(x)\widetilde L_q(x)$，$Z=\sum_{p,q}Z_{pq}$。对任意固定 $\kappa>0$ 和 $g(n)\ge\kappa A_n$ 的任意趋于无穷列，存在 $t_n\to\infty$ 使
$$
 \boxed{\qquad
       \limsup_{\rm box}\mathbb E\sum_{p,q} Z_{pq}
                   \mathbf1_{\{Z_{pq}\le t_n\}}=o(D_n).
 \qquad}                                                         \tag{2}
$$
因此贡献平均重叠的几乎全部质量都来自单对重叠发散的样本部分。即使探测时只问两份中的各一条实际迹，也不能把相遇算成孤立的共同点。

## 定量形式

取充分大的二进半径 $r=2^i$，保留
$$
 \mathcal R=\left\{i:\ r^{5/2}g(r)=\max_{0\le k\le i}2^{5k/2}g(2^k),
                         \quad g(2r)\le 2^{-13/10}g(r)\right\}.
$$
固定任一非空有限 $I\subset\mathcal R$，令 $r_-,r_+$ 为最小、最大半径，$r_+^{30}\le n$。沿用[相遇下尾 (2)](rootcollision.md)的指数分块及权重
$$
 \begin{gathered}
  I_j=I\cap[1024^j,1024^{j+1}),\qquad u_i=D_r/\mathcal B_r,\quad
  w_i=u_i/\max(1,\sum_{k\in I_j}u_k),\qquad V=\sum_{i\in I}w_i,\\
  \epsilon_i=\sqrt{\Delta_r}+(\log r)^{-1/2},
 \end{gathered}
$$
$\Delta_r$ 是[单壳根迹 (4)](rootring.md)的固定光滑窗四阶亏损，W 给 $\epsilon_i\to0$。有模型常数 $c,C>0$ 使
$$
 \limsup_{\rm box}\Pr_{**}\left\{
   \sum_{x\in a+Q_{3r_+}} L_P(x)\widetilde L_Q(x)
                  \le c\,\mathcal B_{r_-} V\right\}
 \le \frac{C}{V}\left(1+\sum_{i\in I} w_i\epsilon_i\right)
                     +\frac{C}{\sqrt{\log n}} .                   \tag{3}
$$
相较于[真实根与探针](enddirection.md)，这里第二条也是一条真实根迹。关键是把条件壳命中改为**点上**的条件一阶下界。仅有两份样本各自的壳命中并不保证它们命中同一个点。

## 保留探测点

先取合格镜面距离 $N$，即 $B=g(2N)\ge\kappa_0 A_N$，$N\ge r^{16}$。本段仍用 $a$ 表示根，$b$ 为镜像。取 $A=A_r$，令 $D_1,D_2$ 分别以 $a+r e_2,a+2r e_2$ 为中心，半径 $\lfloor h r\rfloor$，$h>0$ 固定充分小。记
$$
             T=X_r^{-1}\sum_{y\in D_1}\Lambda_y .
$$
单份根期望记 $\mathbb E_*$，$f$ 是[条件命中 (1)](rootprefix.md)允许的旧读数，取值 $[0,1]$，半径 $H\le r^{1/64}$，$p=\mathbb E_*f$ 为其极限均值。存在与 $f$ 无关的 $e_x\ge0$，$|D_2|^{-1}\sum_{x\in D_2} e_x\le C\epsilon_i$，使
$$
 \begin{aligned}
  \liminf_{\rm box}\mathbb E_*[f\Lambda_x T]&\ge cA p-C A e_x,\\
  \limsup_{\rm box}\mathbb E_*[f\Lambda_x T^3]&\le C A(p+\epsilon_i)
                  \qquad(x\in D_2).                              \tag{4}
 \end{aligned}
$$

为证第一式，置 $u=G_{ay},v=G_{ax},w=G_{xy}$，点名也表示单位荷，$C(U)$ 表 Fourier 荷矩。定义
$$
       d_{xy}=\frac{|C(a+x-y-b)-B(w+u)|}{B A}.
$$
由[镜面读数的饱和估计](rootread.md)，其双盒均值至多 $C(\sqrt{\Delta_r}+\sqrt{r/N})$。该文 (4) 是逐点的三条上界。反射给 $F_+(1)/B\ge C(a+x-y-b)^2/B^2\ge(w+u)^2-C A^2 d_{xy}$，其中 $F_+$ 是该文 $a+x-y$ 与其镜像的六点矩。对 $1-f$ 用该文第一条上界并相减，对 $f$ 用其余两条上界。按该文末节的双标记反转及相消，先不平均 $x,y$，由[双端独立性](endbox.md)把四个单端乘积读数换成 $p$，得
$$
  2\liminf_{\rm box}\mathbb E_*[f\Lambda_x\Lambda_y]
    \ge (uw-vw-uv-v^2)p-C A^2(d_{xy}+\epsilon_i).
$$
这里 $\sqrt{r/N}+(1+H)^{24}A\lesssim\epsilon_i$。由下降阈值 $2^{-13/10}<\sqrt2-1$ 及纪录位置比较，括号至少为 $c A^2$，见[两盒计算](rootprefix.md)。只在 $y$ 上求和，取 $e_x=\epsilon_i+|D_1|^{-1}\sum_{y\in D_1}d_{xy}$，得第一式。

第二式作一次五标记计算。在 $D_1$ 中取 $y_1,y_2,y_3$ 两两相距至少 $l$，$1\le l\le r$，$l=1$ 时也允许重合。则
$$
  \limsup_{\rm box}\mathbb E_*
       [f\Lambda_x\Lambda_{y_1}\Lambda_{y_2}\Lambda_{y_3}]
          \le C (p+\epsilon_i) A^2 A_l^2 .                       \tag{5}
$$
说明[条件命中的分组删链 (4)](rootprefix.md)在这里的计数。连根共五标记，保留根的两枚正标签，其余四标按迹的先后交替取符号，对不经根的迹可任选起始符号。翻转各段到相应的物理镜面荷，只保留连接顺序，得到有限个带 $f$ 的镜面矩上界。切断顺序和标签复原的计数同该文，重合点也用标号接合和单纯形矩。固定两旧盒的物理有向重数后，根团与镜像团各有奇数条对外连接。

* 若各只有一条，则总共五条组间连接。至少一条跨面，至多两条在三点组或其镜像内。故配对乘积至多 $C B A^2 A_l^2$，用了 $A\le C A_l$。两团互连时保留联合读数，否则保留两个单端的乘积读数，和[镜面读数 (4)](rootread.md)相同。前者给 $p$，后者由双端独立性给 $p+O(\epsilon_i)$，配分比至多 $\exp(C(1+H)^6 B^2)$。跨面伙伴即使偏移 $O(r)$，也仍为合格远端。
* 若至少一团有三条或更多对外连接，抽取六条保留一条跨面，乘积至多 $C B A^3 A_l^2$。丢去 $f$，最多指定十二个旧盒副本，用下降阶乘恢复其余重数的全图荷矩，位置代价至多 $C(1+H)^{36}$。多出的 $C(1+H)^{36}A\lesssim r^{-7/16}$ 可吸收。

除以 $B$ 得 (5)。为求和，只在 $D_1$ 分格。用[每盒三标记的格子递推](rootprefix.md)，固定充分大的二次幂 $P_0$，格边长 $s$ 每层缩小 $P_0$ 倍，未分离的三次方以系数 $500^3$ 传给子格，分离项取 $l=\max(1,s/P_0)$，底层允许重合。第 $k$ 层所有格的三点数至多 $C r^3 s^6$。纪录给 $s^3 A_l\le C P_0^3 X_r(s/r)^{1/2}$，故乘以 $X_r^{-3}$ 后第 $k$ 层贡献至多
$$
      C_{P_0}(p+\epsilon_i) A^2 r^3 X_r^{-1}
           (500^3/P_0)^k .
$$
取 $P_0>500^3$ 求和，即得 (4) 第二式。

现在令 $L_x^r$ 表从两枚根外腿出发的两条分支各自在首次到达 $a+\partial Q_{r^8}$ 前占据的接合份额之和。取大常数 $K$。在 $T>K$ 上 $T\le T^3/K^2$，故由 (4)，
$$
   \liminf_{\rm box}\mathbb E_*[f\Lambda_x]
         \ge c' A p-C' A e_x .
$$
由[逆向晚返估计](rootprefix.md)，固定 $x$ 处有活动接合不属于这两条前缀的概率上极限至多 $C(r^8)^2 A_{r^8}^2\lesssim r^{-24/5}$。这是该文切口估计只对外壳点求和，使用[四点行列式](conedrop.md)的 $A_l\lesssim l^{-13/10}$。由于 $A\gtrsim r^{-2}$，$\Lambda_x$ 可换成 $L_x^r$，扩大误差常数即可。

固定 $r$，沿[合格镜面距离](../os/reflection.md)送 $N\to\infty$，$\kappa_0$ 固定取小。$L_x^r$ 只读半径 $r^8+2$，由[双端局部极限](densityfree.md)得到无限根的同一不等式。每个 $x$ 的 $e_x$ 可取共同子列极限，因为这些数非负且和有界，与读数 $f$ 无关。在无限根记号下，总结为
$$
 \boxed{\quad
 \mathbb E_*[f L_x^r]\ge c A_r\mathbb E_* f-C A_r e_x,\qquad
 \sum_{x\in D_2}e_x\le C r^3\epsilon_i .
 \quad}                                                           \tag{6}
$$
允许读已用接合的份额，条件于接合的单纯形核不依赖箭头。固定盒的局部收敛是全变差收敛，故 (6) 同时对每个允许的可测 $f$ 成立。临界性用于端点解耦、纪录位置比较和晚返控制。

## 两份独立根

先在两份独立无限根上算。为避免记号混淆，记 $D_2(r)$ 为上述远盒，$D_r$ 仍是 $r^3 A_r^2$，置
$$
          U_i=\sum_{x\in D_2(r)} L_x^r \widetilde L_x^r .
$$
若 $f$ 为两份旧读数的任意联合 $[0,1]$ 值函数，固定第二份样本，对第一份用 (6)，再对第二份用 (6)。由[触面二点上界](../sector/residue/fold-moment.md)取根及 $x$ 后令合格距离趋于无穷，有 $\mathbb E_* L_x^r\le C A_r$。于是
$$
 \begin{aligned}
 \mathbb E_{**} [f L_x^r\widetilde L_x^r]
 &\ge c A_r\mathbb E_{**}[f\widetilde L_x^r]
                  - C A_r e_x\mathbb E_*\widetilde L_x^r\\
 &\ge c^2 A_r^2 \mathbb E_{**} f-C' A_r^2 e_x,\\
 \mathbb E_{**}[f U_i]&\ge c' D_r\mathbb E_{**}f-C D_r\epsilon_i .
 \end{aligned}                                                     \tag{7}
$$
这里没有假定在给定联合旧事件后两份仍独立。

由[触面三标记 (10)](../sector/residue/third.md)，把前缀放大到所有活动迹并用根偏置，有
$$
 \mathbb E_* L_x^r L_y^r\le C(A_r^2+A_r G(x-y)),
 \qquad x,y\in D_2(r).
$$
若 $s=2^k\ge16r$，$x\in D_2(r),y\in D_2(s)$，则同一公式把孤立点取为 $y$，有
$$
 \mathbb E_* L_x^r L_y^s\le C(A_s^2+A_s G(x-a))\le C' A_s A_r .
$$
两式都是先在合格有限距离下对真空三标记除以根处跨面二点，再送距离至无穷，只保留两个固定前缀。独立性使这两式可以取平方再求和，得到
$$
 \mathbb E_{**} U_i^2\le C D_r\mathcal B_r,\qquad
 \mathbb E_{**} U_i U_k\le C D_r D_s\quad(k\ge i+4).
$$
用了 $D_r\lesssim\mathcal B_r$ 和平方泡图固定倍增。

保留总权较大的奇块或偶块，记 $Z_j^*=\sum_{i\in I_j} w_i U_i/D_{2^i}$，$\tau_j=\sum_{i\in I_j}w_i\le1$。上两式及相邻指标的 Cauchy–Schwarz 给 $\mathbb E (Z_j^*)^2\le C\tau_j$，因为 $w_i\le D_{2^i}/\mathcal B_{2^i}$。前一个保留块的最大半径 $s$ 与本块任意半径 $r$ 满足 $s^8+2\le r^{1/64}$。故以此前各块读数为条件的均值 $m_j$ 满足
$$
    \mathbb E(c'\tau_j-m_j)_+\le C\sum_{i\in I_j}w_i\epsilon_i
$$
（在 (7) 取相应亏损事件的指标）。鞅差正交给 $\mathbb E(\sum_j (Z_j^*-m_j))^2\le CV$。由 Markov 与切比雪夫，$\sum_j Z_j^*$ 小于 $c' V/4$ 的概率至多为 (3) 右边第一项。各点至多被四个环带覆盖，而 $w_i/D_{2^i}\le1/\mathcal B_{r_-}$，故无限根的共同份额和至少为 $\mathcal B_{r_-}\sum_j Z_j^*/4$。

回到有限镜面距离时，联合事件只需两份半径 $r_+^8+2$ 的前缀，先比较这些前缀再放大到整条迹。[任意端向增长盒 (1)](enddirection.md)取 $8/30<\lambda<2/7$，两份合计的全变差代价为 $C/\sqrt{\log n}$，得到 (3)。按[相遇权重发散证明](rootcollision.md)，取所有充分大且 $r^{30}\le n$ 的下降纪录时，$V\to\infty$，$\sum w_i\epsilon_i=o(V)$，并且 $3r_+\le n^{1/20}$ 对充分大的 $n$ 成立。这证明 (1)。在无限根的同一概率空间内，总共同份额和支配上述各次截断，故几乎处处无穷。

## 去掉选根偏置

对窗内任意点 $x$，以它为共同根的独立选迹律记为 $\Pr_{**,x}$。有限盒上逐项有
$$
 \mathbb E\sum_{p,q} Z_{pq}\mathbf1_{\{Z_{pq}\le t\}}
   =\sum_{x\in W_n} (G^{\rm box}_{x,x'})^2
                      \Pr_{**,x}\{Z_{PQ}\le t\}.
$$
这是按两份各自的份额取样的恒等式。去掉距窗边界小于 $2n^{1/20}$ 的点，它们至多贡献 $C n^{2+1/20} A_n^2=o(D_n)$。其余点的镜面距离介于 $7n/8$ 与 $9n/8$，(1) 的探测盒留在 $W_n$ 内。对固定 $t$，右侧概率的自由盒上极限一致为 $o(1)$，因 (3) 对全部足够大距离适用。由 $G_{x,x'}\lesssim A_n$，得到左侧为 $o(D_n)$，再让整数门槛沿对角列缓慢趋于无穷即得 (2)。这一步的上界对任意 $n$ 均成立，合格性只为保证 $\mathbb E Z\asymp D_n$。

(2) 控制的是单对重叠**小**的部分。要由[最大重叠判据 (4)](rootbubble.md)排除 W，还须在未偏置律下排除 $\Pr\{\max Z_{pq}\gtrsim\mathcal B_n\}\asymp D_n/\mathcal B_n$ 沿坏尺度成立。上述根偏置恰好放大这类罕见的大重叠，发散本身不能排除它。
