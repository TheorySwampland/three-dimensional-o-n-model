# 有共同磁腿的两种宽度只付一份一荷比

**原格推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，取[非零全格距磁极限 W](../normalization.md)。以下不用 H。对[两个宽度的折点](../operator/corner.md)，相邻两个主项的夹角代价只由宽度比和普通二点决定。幂不依赖折点位置和背景荷数，常数允许依赖固定荷数。

## 一枚不同的标签

记 $C(P)=E_\infty z^P$，$G(x,y)=C(x-y)$，$g_t=a_t^2=G(0,te_1)$。在点表中 $A=U_d$、$B=U_D$ 分别表示 $Q_d,Q_D$ 上均匀概率，$1\le d\le D\le h/C_*$。$\vartheta$ 关于第一坐标 $h$ 反射位置，$C_*$ 充分大。每次出现的标签都独立取样。$P$ 是固定张数 $k-1$ 的任意同心正窗列表，每窗宽度在 $[1,h/C_*]$。$N(P)^2=C(P-\vartheta P)$。

则
$$
 \boxed{\qquad
       \frac{C(P+A-\vartheta(P+B))}{N(P+A)N(P+B)}
                      \ \ge\ c_k\,\frac{a_D}{a_d}.
       \qquad}                                                     \tag{1}
$$
若 $d=hM^{-\alpha+o(1)},D=hM^{-\beta+o(1)}$，$0<\beta<\alpha$，$M\to\infty$，则负的 $M$ 底对数上极限至多 $\Delta(\alpha-\beta)$。结合[相邻活跃项 (3)](../operator/corner.md#有共同背景的内积)，在折点 $v$ 上可取 $v$ 与此值中较小者。下面先给出不需要反射两端互为镜像的比较。

## 同一背景在两座窗上的行

取 $Q$ 为对面 $Q_{h/10}(2he_1)$ 中任意 $k-1$ 枚确定负标签的位置和，也可将每枚标签各按非负概率独立平均。定义
$$
       K(x,y)=\frac{C(P+x-Q-y)}{C(P-Q)} .
$$
此处 $x,y$ 是任意格点或非负端权。分母严格正。对于不同宽度的两张表，可取**共同**子集 $E_d\subset Q_d,\ E_D\subset Q_D$，各自比例至少 $1/2$，记其均匀概率为 $A_0,B_0$。对任意对面标签 $y$，有
$$
  \boxed{\qquad
   c_k\,\frac{K(A_0,B_0)}{g_D}
         \ \le\ \frac{K(A,y)}{K(B,y)}
         \ \le\ C_k\,\frac{g_d}{K(B_0,A_0)} .
     \qquad}                                                       \tag{2}
$$
且
$$
                   K(A_0,B_0)K(B_0,A_0)\ge c\,g_D^2 .              \tag{3}
$$

确实可在两窗上各用[整数背景的大集合 (2)–(3)](../winding/quorum.md#结论)。当 $P,Q$ 有窗时，每枚窗独立接一枚虚点，边强为对应概率乘 $\epsilon$，在虚点上放相应的一枚标签。按[保留其它窗的虚点提取](../twoleg/reflection.md#在含有宽窗的背景中取大集合)在固定格盒、固定位置表上送 $\epsilon\downarrow0$，再让自由图穷竭。两个集合可沿共同子列保持不变。大集合所需普通二点下界和行和上界只用 W，虚点边强可按每份有限图取足够小。共同背景分母及每份分子有相同的首项因子。由此 $K$ 在 $A_0,B_0$ 都有
$$
         K(u,v)\gtrsim_k K(u,F)K(F,v)/g_l ,
       \qquad (F,l)=(A_0,d)\ \text{或}\ (B_0,D)
$$
对任意非负端权 $u,v$ 成立。又由[双份 Ginibre](../../infrared/charged.md#证明)，逐点有 $K(u,v)K(v,u)\ge G(u,v)^2$。在 $E_d\times E_D$ 对这项取平方根再用 Cauchy，$G(u,v)\ge c g_D$，即得 (3)。

对对面标签 $y$ 有 $K(A_0,y)\asymp_k K(A,y)$ 及 $K(B_0,y)\asymp_k K(B,y)$，由[只更换一枚正标签 (1)](../twoleg/reflection.md#结论)得到。故
$$
 \begin{split}
     K(A,y)&\gtrsim K(A_0,B_0) K(B_0,y)/g_D,\\
     K(B,y)&\gtrsim K(B_0,A_0) K(A_0,y)/g_d .
 \end{split}
$$
这里 $K(A,y)\ge K(A_0,y)/2$，另一窗同样。即得 (2)。任意两枚可用的 $y,y'$ 的比值 $K(A,y)/K(B,y)$ 因此只差至多 $C_k g_d/g_D$ 倍。选 $Q=\vartheta P$、$y=\vartheta B$ 在 (2) 左式，$y=\vartheta A$ 在右式，取商并用 (3)。因镜面反射使两份交叉磁矩相同，开方后得到 (1)。

## 把额外一枚对面腿也留在比较中

另取 $P=iA+bB$，$i\ge1,b\ge0$，$Q$ 与 $P$ 同长仍在对面。取任意一枚对面概率标签 $y$，令
$$
   r=\frac{C(P-A+B-Q)}{C(P-Q)},\qquad
   r'=\frac{C(P+B-Q-y)}{C(P+A-Q-y)} .
$$
$P-A$ 表示去掉其中一枚 $A$ 标签。则
$$
            \boxed{\qquad
                    c_k r\le r'\le C_k (g_d/g_D)r .
            \qquad}                                                 \tag{4}
$$
由[单腿换宽](../twoleg/width.md#一根内腿)可知 $r\gtrsim_k1$。对 (2) 中的集合，先看 $K(B_0,A_0)$。用 $K(B_0,A_0)\le4K(B,A)$，在 $C(P+B-Q-A)$ 中[先读新增负腿的直配](../stress/ring.md#保留真实配对)。它接到一枚宽窗正腿时给 $G(B,A)\lesssim g_D$，其余表正是 $P-Q$；接到一枚窄窗正腿时给 $G(A,A)\lesssim g_d$，其余表为 $P-A+B-Q$。故
$$
                         K(B_0,A_0)\lesssim_k g_d r .
$$
又 (2)–(3) 给 $r'\lesssim_k g_D/K(A_0,B_0)\lesssim_k K(B_0,A_0)/g_D$，证得上界。

下界也可只用两份差荷表。把两种窗各接到自己的虚点，同一窗的所有标签共用一枚虚点。$Q$ 的共同标签也逐个在两份中共用一枚虚点。比较两表
$$
                  P+A-Q-y,\qquad P-A+B-Q .
$$
其差在虚点上是 $2A-B-y$。在[差向换位 (3)](../../large-charge/dipole.md#输入和交换)中从一枚 $A$ 出发，无论接到 $B$ 还是 $y$，换位后都是 $P+B-Q-y$ 和 $P-Q$ 两表，次序或互换。因每枚虚点的总出现次数不变，送耦合到零消去各自首项的公共幂，虚点处余下的阶乘只依赖 $k$。所得正是 $r\le C_k r'$。同理互换两种窗在该下界中的地位，可知加入一枚宽窗正标签和一枚任意对面标签只让同侧由窄到宽的比值至多增大固定倍。

若 $b>0$，定义
$$
                r_+=\frac{C(P-Q)}{C(P+A-B-Q)} .
$$
在 (3) 以外还有
$$
                   K(B_0,A_0)K(A_0,B_0)
                              \gtrsim_k g_d g_D\,r/r_+ .           \tag{5}
$$
在第一因子中，将 $P$ 的一枚窄窗正标签限制到 $E_d$，与新增 $A_0$ 负腿一起平均。按整荷余弦的 Ginibre 比较，两种朝向因取样相同而相等，故给出因子 $G(A_0,A_0)\gtrsim g_d$。其余宽窗正标签 $B_0$ 可换回 $B$，只须固定倍，用[一枚标签的正比例子集](../twoleg/reflection.md#结论)。得 $K(B_0,A_0)\gtrsim_k g_d r$。第二因子同理限制 $P$ 中一枚宽窗标签，得到 $K(A_0,B_0)\gtrsim_k g_D/r_+$。乘积即得 (5)。因而 $Q=\vartheta P$ 时，(1) 的右侧还可增至 $c_k\sqrt{r/r_+}$。

以上只在共同背景中替换一枚标签。多枚标签同时变宽时，单靠三角不等式不能把幂次小的归一化内积下界相乘。

## 多枚替换的交叉差

对两张等长同心窗表 $T,U$，令
$$
    H(T,U)=-\log C(T-\vartheta U),\qquad
    L(T,U)=H(T,U)-[H(T,T)+H(U,U)]/2 .
$$
正性和反射 Cauchy 给 $L\ge0$。前 $m$ 个标签由半径 $d_i$ 改成 $D_i\ge d_i$，其它标签不改，得 $U$。全部半径至多 $h/C_*$。有
$$
 \boxed{\quad
   L(T,U)\le C_k+
     \frac12\sum_{i,j=1}^m
             \min\left\{\log(g_{d_i}/g_{D_i}),
                         \log(g_{d_j}/g_{D_j})\right\}.
  \quad}                                                           \tag{6}
$$
依次替换，得 $T=T_0,\ldots,T_m=U$。在数组 $H(T_i,T_j)$ 上用二重望远镜求和。每一处相邻交叉差正是固定本侧和对面背景以后，只变一对标签的对数比差，故由 (2)–(3) 以 $C_k+\log(g_{d_i}/g_{D_i})$ 控制其绝对值。反射后再用一次可把 $i$ 换成 $j$。全部交叉差相加的绝对值为 $2L(T,U)$。这就证明 (6)，没有把归一内积连乘。若所有 $d_i=d,D_i=D$，上文的对数单位下总代价不超过 $m^2\Delta(\alpha-\beta)$。

## 同侧费用的离散增量

沿[两窗混合](../twoleg/mixture.md#一族磁窗)的同一列 $M,h$ 与两宽度指数 $\alpha,\beta$，用
$$
 \begin{gathered}
  E_{i,b}=-\lim\log_M\big[N(iA+bB)/a_h^{i+b}\big],\qquad
  u_{i,b}=E_{i,b}-E_{i-1,b+1}\quad(i\ge1),\\
  f_j(\alpha)=E_{j,0},\qquad f_j(\beta)=E_{0,j},
        \qquad \mu_j=f_j-f_{j-1}.
 \end{gathered}
$$
则
$$
 \boxed{\begin{aligned}
     u_{1,b}&=0,\qquad 0\le u_{i,b+1}\le u_{i,b},\\
     0&\le u_{i+1,b}-u_{i,b}\le2\Delta(\alpha-\beta),\\
     0&\le \mu_j(\alpha)-\mu_j(\beta)
                    \le u_{j,0}\le2\Delta(j-1)(\alpha-\beta).
 \end{aligned}}                                                     \tag{7}
$$
$u_{1,b}=0$ 用[一枚中介 (6)](../twoleg/mediate.md#宽度轮廓与角度)，非负性用逐腿换宽。把 $N(iA+bB)^2$ 与 $N((i-1)A+(b+1)B)^2$ 的比，先只在一侧改一枚标签，再在另一侧改其镜像。故 $u_{i,b}$ 是两份同侧展宽比的对数之和乘 $1/2$ 的极限。两份的对面背景各自固定，分别为原表和已展宽表。把正反两侧各加一枚 $A$，正好对这两个比值各用一次 (4)；各加一枚 $B$ 时用 (4) 后的互换结论。由正规变化得到前两行。末行左式用[混合比的保序 (3)](../twoleg/mixture.md#一族磁窗)，其余由
$$
       \mu_j(\alpha)-\mu_j(\beta)
             =u_{j,0}+\sum_{i=1}^{j-1}
                          (u_{i,j-i}-u_{i,j-i-1})
$$
及前两行即得。此处两份对数若单独未取极限，先在原格把两不等式相加，合计以后才取极限即可。
