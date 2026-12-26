# 低能带上的联合双交换

**研究推导，待复核。** 三维最近邻各向同性 XY，在零场 $\beta_\chi$ 的真自由整数面上，令 $A$ 为正转移，$H=-\log A$，$P_h=\mathbf1_{H\le h}$。取同心方窗 $Q_r=[-r,r]^2$，规定
$$
     \mathcal A=\mathcal B(Q_{\epsilon R}),\qquad
     \mathcal B=\mathcal B(Q_R)' ,
$$
后者是整个余因子。下述结论只用立方压强余项 $o(R)$。关键是把矩阵元两侧所见的辅助放到**整个联合代数**，并允许中间有高能态。

## 结论

有 $\epsilon,c,\lambda>0$ 及实光滑函数 $D_R$，取值在固定有界区间，满足
$$
 \begin{split}
     D_R(a)&=a\quad(0\le a\le 4\lambda),\\
     D_R(a)&=D_\infty(R)\quad(a\ge h_0),
 \end{split}
 \qquad 0\le D_R'\le1 ,
$$
其中 $h_0$ 固定。线性规则
$$
       E_R(X\otimes Y)=P_\lambda[[D_R(H),X],Y]P_\lambda,
               \qquad X\in\mathcal A,\quad Y\in\mathcal B
$$
有唯一正规延拓到空间张量积，且
$$
                  \boxed{\qquad
                \|E_R\|_{\rm cb}\le e^{-cR}.\qquad}                  \tag{1}
$$
即使 $Z\in\mathcal A\,\bar\otimes\,\mathcal B$ 不是有界项数的乘积和也可直接测试。另一个表述是，在各自任意正交基上，令 $X_{ab},Y_{ij}$ 为矩阵单位，$\psi_k\in P_\lambda\mathcal H$，$\sum_k\|\psi_k\|^2\le1$，则联合矩阵
$$
                \big[\langle\psi_k,E_R(X_{ab}\otimes Y_{ij})
                                          \psi_l\rangle\big]_{kai,lbj}
$$
的迹范数至多 $e^{-cR}$。这是将参考空间上的矩阵单位一并列入 (1)，取矢量态所得的密度矩阵转置。左右向量也可不同，只须各自的平方和至多一。

## 同层乘积的有限余维

对任意固定 $h,M>0$，考虑线性映射
$$
              \Phi_h(X)(Y)=P_h X Y P_h
$$
从 $\mathcal A$ 到 $\mathcal B$ 上取值在真平面算子中的正规完全有界映射空间，后者用完全有界范数。用 $\|\cdot\|_{\rm nuc}$ 表示对第一变量按正规泛函展开的核范数，即在
$\Phi=\sum_i\omega_i\otimes L_i$
中取 $\sum_i\|\omega_i\|_1\|L_i\|_{\rm cb}$ 的下确界。存在正规有限秩映射
$$
       QX=\sum_{i=1}^{r_R}\omega_i(X)X_i,\qquad
       r_R=e^{o(R)},\quad\|\omega_i\|_1\le1,\quad \|X_i\|\le2
$$
使得
$$
       \boxed{\qquad
       \|\Phi_h(1-Q)\|_{\rm nuc}\le e^{-MR}.\qquad}                  \tag{2}
$$
同一个 $Q$ 还可使 $X\mapsto P_h(X-QX)P_h$ 的核范数有相同界，直接在 (2) 取 $Y=1$ 即得。

取 $P=201$，$d=5P\,2^j$，$R/4\le d\le R/2$。先估计
$$
                       A^{d/2} X Y A^{d/2}.                          \tag{3}
$$
任意固定大周期横截面先用顶特征值归一的正转移。照[开口时间段的 Cauchy 不等式 (2)–(4)](../action/defect.md#一个算子不等式)，取 $T=d$，切出宽 $d$、高 $3d$ 的内区。$X,Y$ 各自作用在内外，且离分隔面有正比例余量。只取时间零这一层，**所有权都用恒等**。对收缩 $X,Y$，在 (3) 取算子范数平方后，外图去掉任意带辅助的 $Y$，只剩空载局部缺柱。原格转移若未归一，以 $N$ 表示横截面边长，有
$$
           \|B_{\rm out}(Y)\|
              \le \exp\{2(N^2-3d^2)T p+o(d)\},                    \tag{4}
$$
其中 $p$ 为全格单位格点对数配分。具体取小周期 $n=16d$，$N$ 为其任意大整数倍，按[缺柱棋盘 (5)](../action/defect.md#只复制局部缺柱)后只须估计 $n,n,T$ 上四孔的外双面。沿 $y$ 读两个穿孔段，每段长 $3d$，两份余条带相接为两个 $x$ 圆，周期均为 $2(n/2-d)$。两段之间各留长 $n/2-3d$ 的整圆。将该段两份转移在对应的缺孔端部直接配对，Hilbert–Schmidt 范数至多为两个整圆转移的 Hilbert–Schmidt 范数乘积。再沿 $y$ 将四段相乘取迹，只付普通正交热迹，见[四孔短图 (2)](../equality/four.md#在短图上合并四个柱)。故四孔的费用至多为体积主项乘 $e^{o(d)}$。此处未用该文的选权及时间分段，不需要其 $q\ge4$。由原格 $N$ 方向压强估计或保留原分母 $\|T_N\|$，(4) 一致于横截面放大。

内图如[短内柱](../action/defect.md#内柱的短图)取 Hilbert–Schmidt 范数平方，时间周期成为 $2d$，沿 $x$ 两份内区相接为周期 $2d$。沿 $y$ 只抽出中央 $2d$ 的板核 $B_X$，用该截面空转移范数的 $2d$ 次方归一。两边各剩 $d/2$，是同一个端向量和共轭。两端的平方范数等于短内区宽高均为 $d$、时间周期 $2d$ 的无权内双面配分。由[矩形内双面 (2)](../equality/thermal.md#热迹与端角)，其对数至多是体积主项加 $Cd$。所以
$$
            \|B_{\rm in}\|^2
                \le \exp\{4\cdot 3d^2T p+Cd+o(d)\}\,\|B_X\| .
$$
$B_X$ 中有两时间槽，每槽两枚互离的 $X$ 及其镜像。在 $y$ 上将该板再取 Hilbert–Schmidt 范数平方，所得周期为
$$
                         (x,y,t)=(2d,4d,2d).
$$
八枚插入都在 $t$ 切口，中心分别是 $(id,2md,kd)$，$i,m,k\in\{0,1\}$，允许有界格步舍入。正是[两次斜反射的式 (4)](../action/rank.md#统一的归一化)。其证明对任意足够小的固定 $\epsilon$ 适用，只要求原件在各次反射时不碰边，中心一格舍入不改变各板的正比例空隙。

以 $L\ge1$ 记末图上的谱截止参数。要求[未反射原件的坐标 (13)](../action/rank.md#在最后的横截面作一次低能截断)同为零，若原件被取了伴随或共轭则先将坐标一并共轭为线性泛函。最终低高分解中有一个能量超过 $L/d$ 的端，至少一段固定比例热隙付 $e^{-c_0L}$，其余全部热迹只付 $e^{o(d)}$。两轮奇数斜反射的固定次根不依赖 $L$。故合并上述范数不等式和顶特征值的体积下界，得
$$
       \big\|Y\mapsto A^{d/2} X Y A^{d/2}\big\|_{\rm cb}
              \le e^{Cd-c_1L+o(d)}\|X\| .                            \tag{5}
$$
$C,c_1>0$ 一致于 $L,d$。此处和[无一致压强的坐标估计](../action/rank.md#无一致压强时的次指数版本)一样，坐标数对每个 $\eta>0$ 至多为 $e^{\eta L+o_\eta(d)}$，同时适用于所有 $L$。只须用最后周期截面的固定小比例热迹。所有高次迹先取连续有限秩核，在最后一步保留原件低低块的误差项，然后用三角投影强逼近即可去掉核的限制。

先在固定格距、有限外部和有限辅助上用[真平面极限](../action/defect.md#合并)，再由正规性和有限支撑的强稠密性，(5) 保持到整个余因子。两端限制能带 $P_h$ 后撤去 $A^{d/2}$ 只多付 $e^{hd}$。现在用[有限维商和相邻差](amplify.md#从算子范数到完全有界范数)的证明，像空间换成上述完全有界映射空间。对 $L$ 的每一整数值取有限维商的 Auerbach 提升 $Q_L$，相邻差 $\Phi_h(Q_{L+1}-Q_L)$ 在其像空间按 Auerbach 基展开，核范数至多是通常映射范数乘两秩之和。系数泛函均为正规。取 $\eta<c_1/8$，从 $L_0=\lceil C_M d\rceil$ 向无穷求和，$C_M$ 充分大即得 (2)。在 $L=L_0$ 的秩为 $e^{o(d)}$，因对每个固定的 $\eta>0$ 均有上述坐标数界。这个步骤允许在 (5) 中付 $e^{Cd}$，故不用优化角棱权。

## 低高平坦的谱多项式

取大整数 $m$，令
$$
 p_m(z)=\sum_{k=\lceil m/2\rceil}^{m}{m\choose k}z^k(1-z)^{m-k},
       \qquad Q_m(z)=\int_z^1 p_m(u)\,\frac{du}{u}
                       =\sum_{l=0}^m q_l z^l .
$$
这里重新以 $Q_m$ 表示数值多项式。系数绝对和至多 $2\cdot3^m$。$0\le p_m\le1$ 在 $[0,1]$ 上成立，且对某个固定充分小的 $\delta>0$，
$$
 \begin{array}{ll}
   |1-z|\le2\delta &\Longrightarrow
          |1-p_m(z)|+|Q_m(z)+\log z|\le C e^{-c_2m},\\
   |z|\le2\delta &\Longrightarrow
          |p_m(z)|+|Q_m(z)-Q_m(0)|\le C e^{-c_2m}.
 \end{array}                                                         \tag{6}
$$
确实在两端分别用二项式余和及原和，每项含小因子的次数至少 $m/2$，积分时 $z=0$ 的分母由正幂吸收。故 $a\mapsto Q_m(e^{-a})$ 在 $a\ge0$ 上一致有界。取光滑 $\chi:[0,1]\to[0,1]$，在 $z\ge1-\delta$ 等于一，在 $z\le1-2\delta$ 等于零。把 $p_m(z)$ 在靠近一处改为 $\chi(z)+(1-\chi(z))p_m(z)$，在靠近零处再乘 $1-\chi(1-z)$。相应积分记为 $D_R(a)$，积分下限为 $e^{-a}$，其中 $m=\lfloor\kappa d'\rfloor$，$d'\asymp R$ 将在下节选定。则
$$
   \|D_R-Q_m(e^{-\cdot})\|_\infty\le C e^{-c_2 m},
    \qquad 0\le D_R'\le1 .
$$
低、高两段均满足所需精确条件，$h_0=-\log\delta$ 即可。

## 以共同全纯图求导

换用[开口时间段的共同复时间 (2)–(3)](../action/unit.md#有界宽的共同复时间)的 $d',L'$，与上文估计 (2) 所用 $d,L$ 相互独立。取任意一个固定的严格速度余量即可，$L'/d'$ 固定。对任意收缩 $X,Y$，$Y$ 可带辅助，有 $F(z)$ 在固定半径 $r>0$ 的盘上全纯，模至多 $e^{o(d')}$，且在 $0\le l\le\kappa_0 d'$ 的整格点上
$$
     F(l/d')= A^{L'-l}X A^l Y A^{L'}+O(e^{-c_3d'}),\quad
     F(-l/d')= A^{L'}Y A^l X A^{L'-l}+O(e^{-c_3d'}).
$$
公共取样段可取为零的一个固定小邻域，见[稳定取样](../action/sample.md)。算子均在真平面上。取 $P=P_\lambda$，$\lambda$ 充分小。用 $Q_m(A)$ 代替 $D_R(H)$ 并在两端保留 $A^{L'}$，相应双交换为
$$
 \sum_{l=0}^m q_l\big[
    A^l P(F(0)-F(l/d'))P+
             P(F(0)-F(-l/d'))P A^l\big]+O(3^m e^{-c_3d'}).          \tag{7}
$$
因为 $X,Y$ 严格交换，四项分别给 $Q_m(A)XY,-XQ_m(A)Y,XYQ_m(A),-YQ_m(A)X$。

在第一项用 $F(z)=\sum_{j\ge0} C_j z^j$。固定小 $r_1>0$，对 $a\le\lambda, |w|\le r_1$ 有 $|1-e^{-a+w}|\le2\delta$。故由 (6) 对 $Q_m(e^{-a+w})$ 取 Cauchy 系数，得
$$
 \left\|P\left(\sum_l q_l A^l(l/d')^j
                          +\mathbf1_{j=1}/d'\right)\right\|
        \le C e^{-c_2m}\frac{j!}{(r_1 d')^j},\qquad j\ge1 .
$$
由 $\|C_j\|\le e^{o(d')}(2/r)^j$，取 $\kappa>0$ 小于 $\kappa_0$ 且 $2\kappa/(rr_1)<1/2$。直到 $j=m$ 的误差总和仍是指数小，$j>m$ 的余项用系数绝对和直接付 $C e^{o(d')}3^m(2\kappa/r)^m$。于是第一项的主项为 $PC_1 P/d'$，第二项为其反号，左右谱乘子从未与 $C_j$ 交换。缩小 $\kappa$ 使各误差都指数小，再由 (6) 换回 $D_R$，最后取 $\lambda$ 足够小吸收 $e^{2L'\lambda}$，得
$$
        \sup_{\|X\|\le1}
                \|Y\mapsto E_R(X\otimes Y)\|_{\rm cb}\le e^{-c_4R}.   \tag{8}
$$

## 两变量的合并

用 (2) 中 $h\ge\max(h_0,\lambda)$ 的映射 $Q$，取任一固定 $M>0$。双交换写成四项，在每处用 $D_R(H)-D_\infty(R)$，恒等部分恰相消。中间两项 $P X(D_R-D_\infty) YP$ 及 $P Y(D_R-D_\infty) X P$ 只依赖 $P_h X P_h$，另两项只依赖 $P_h XY P_h$。故
$$
        \|E_R((1-Q)\,\cdot\,,\,\cdot\,)\|_{\rm nuc}
                             \le C e^{-MR}.
$$
而 $E_R(Q\,\cdot\,,\,\cdot\,)$ 由 (8) 的核范数上界为 $2r_R e^{-c_4R}$。每项 $\omega_i\otimes L_i$ 通过正规切片 $\omega_i\otimes\operatorname{id}$ 后再作 $L_i$，给空间张量积上范数至多 $\|\omega_i\|_1\|L_i\|_{\rm cb}$ 的正规完全有界映射。求和即得 (1)，唯一性由代数张量积的超弱稠密性得到。
