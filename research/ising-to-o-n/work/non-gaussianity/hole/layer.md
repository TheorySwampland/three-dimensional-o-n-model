# 逐段分摊均衡测度给出完整的对数节省

**研究稿，待复核。** 取[转折尺度](scale.md)的三维临界 XY、W、上指数 $p_+=3/2$、深窗 $K_0$、孔集 $F$ 和同一列二进半径 $R=2^L$。沿这列有固定 $b>0$ 使
$$
       D_R\lesssim L^b,\qquad
       D_{2^i}\gtrsim D_R(i/L)^b\qquad (1\le i\le L).
$$
下文只用这些上、下界，不另用相邻放大比。则
$$
 \boxed{\qquad
         A_R\limsup_{\rm box}\mathbb E C_+(F\cap RK_0)
                    \ \lesssim\ \frac{1}{\log R} .
 \qquad}                                                           \tag{1}
$$
因此对每个固定非负 $v\in C_c^\infty(\operatorname{int}K_0)$ 和取样 $v_R$，可逐样本取 $0\le u\le v_R$ 支于 $RK_0\setminus F$，满足
$$
               A_R\limsup_{\rm box}\mathbb E E(v_R-u)
                     \lesssim_v \frac1{\log R}.
$$
这里常数也可依赖 $K_0,b$ 和模型。相比[统一势门槛 (3)](scale.md)，本页用邻点也必须在更大的尺度低分这一事实，保留一次完整的对数增益。

## 可移动的两个门槛

选 $D>4b+12$，取 $\epsilon>0$ 充分小使 $q=2\epsilon<4096^{-2D}$。采用[分段选壳](scale.md#分开选择多个高权壳)，取
$$
 J_1=\lceil\sqrt L\rceil,\qquad
 J_{j+1}=4096 J_j,\qquad J_s\le L/128<J_{s+1}.
$$
这些段的选法和[条件估计 (4)](scale.md)在 $\delta=1/2$ 时仍成立，$\delta$ 严格小于 $1/2$ 只用于该页最后的统一门槛。对每个 $J_j$，记 $I_j$ 为所选 $m$ 个子区间中所有下降纪录的指标集合。令 $A=F\cap RK_0$，$g$ 为轴向二点函数。对 $z\in A$ 定义只读点集的两个量
$$
 U_j^a(z)=\sum_{i\in I_j}g(32\cdot 2^i)\,
             | A\cap(z+Q_{\lfloor a2^i\rfloor}) |,\qquad a=3,4 .
$$
每个成功的 $i$ 给 $U_j^3$ 至少 $c D_{2^i}$。事实上该壳在两根前缀上的份额至少 $\theta X_{2^i}$，每点总份额至多一，下降纪录给 $g(32\cdot2^i)\gtrsim A_{2^i}$。这里 $z$ 在内区，距边界至少 $5R^{1/31}+2$。因此可取固定小 $c_1>0$，使
$$
 T_j=c_1D_R J_j(J_j/L)^b,\qquad
          \{U_j^3(z)<T_j\}\ \subseteq\ E_{J_j}
$$
在按 $z$ 偏置选根时成立。$E_{J_j}$ 是[前页](scale.md)中用前缀定义的低分事件。包含关系允许不用点集本身作旧读数。

对任意连续的末尾 $k$ 段同时要求 $U_j^3(z)<T_j$，先对固定 $R$ 取自由盒上极限，根律下概率至多
$$
             q^k+C\sum_{h=0}^{k-1} q^h J_{s-h}^{-D}
                       \le q^k+C' L^{-D}.                           \tag{2}
$$
这是从末尾 $k$ 段的第一段开始，依次把此前 $E_{J_j}$ 的交事件代入条件估计。最末 $J_s\asymp L$。对根处的度数用[二阶矩去偏](../../large-charge/rootisolation.md)，得到原律下 $z\in A$ 且这 $k$ 段都不足门槛的概率至多
$$
                  C g(2z_1)\big(q^{k/2}+L^{-D/2}\big).              \tag{3}
$$
$k=0$ 只用触面概率上界。全窗求和时，即便将边界带全部作为失败，仍至多
$$
                       C X_R\big(q^{k/2}+L^{-D/2}\big).
$$
因为深窗内每点 $g(2z_1)\lesssim_{K_0}A_R$，宽 $5R^{1/31}+2$ 的边带占体积的负幂比例。这里和以下没有假设非局部点集的极限律唯一。

## 各处只付最大的成功段

在 $A$ 非空时取[均衡测度](../../large-charge/deepcapacity.md) $\lambda$，使总质量为 $C_+(A)$，在其正支撑上 $G\lambda=1$，并有 $0\le\lambda\le1$。若 $A=\varnothing$ 取零。对每个 $x$ 按满足 $U_j^4(x)\ge T_j$ 的最大 $j$ 分组，记作 $B_j$，完全没有这样的 $j$ 的点另记 $B_0$。有
$$
 T_j\lambda(B_j)
    \le C\#\{y\in A: U_h^3(y)<T_h\ \text{对一切 }h>j\}.               \tag{4}
$$
为证此式，把 $\sum_{x\in B_j}\lambda_x U_j^4(x)$ 按被计的点 $y$ 求和。若 $x,y$ 在此和中成对，则 $|x-y|\le4\cdot2^{4J_j}$。对任意 $h>j$、$i\in I_h$，这小于 $2^i$，所以 $y+Q_{3\cdot2^i}\subseteq x+Q_{4\cdot2^i}$。因此 $U_h^3(y)\le U_h^4(x)<T_h$，这就保留了 (4) 的右端限制。

每个 $y$ 的费用有统一上界。写 $l=|x-y|$，则
$$
      \sum_{\substack{i\in I_j\\4\cdot 2^i\ge l}} g(32\cdot 2^i)
                            \le C g(6l).
$$
若有项，首项的自变量至少 $8l$，其余各项之和用 $A_{2^{i'}}/A_{2^i}\lesssim 2^{i-i'}$ 及首个纪录上的 $g(32\cdot2^i)\gtrsim A_{2^i}$ 控制。$l=0$ 同样允许。对 $y$ 取距它最近的均衡测度正支撑点 $z_y$，则对正支撑上的任意 $x$，$|x-z_y|_1\le 6|x-y|$。故
$$
       \sum_x\lambda_x g(6|x-y|)
                         \le (G\lambda)(z_y)=1.
$$
合并即得 (4)，没有要求均衡势在支撑外至多一。

## 求和

$B_0$ 中每点在全部段的 $U_j^3$ 都低于门槛。由 $J_s\asymp L$，$q^{s/2}\lesssim L^{-D/2}$。用 $\lambda\le1$ 与 (3) 求和，贡献乘回 $A_R$ 后至多 $C D_R L^{-D/2}$。其余各组取 $k=s-j$，用 (3)、(4)，总贡献乘回 $A_R$ 后至多
$$
    C\sum_{k=0}^{s-1}\frac{D_R}{T_{s-k}}
                      \big(q^{k/2}+L^{-D/2}\big)
       \le \frac C L\sum_{k=0}^{s-1}4096^{(b+1)k}
                      \big(q^{k/2}+L^{-D/2}\big)
       \lesssim L^{-1}.
$$
最后用 $4096^{s-1}\lesssim\sqrt L$ 和 $D,q$ 的选择。得到 (1)。[非负纠正](../../large-charge/boxcapacity.md)给出试探势的推论。这里仍未解决正源延拓方向。

## 固定试探势的代价下界

说明这种上界可能达到的精度。取任一固定实的非零光滑 $v$，支撑紧含在正半空间。沿任意满足 $g(R)\gtrsim A_R$ 的半径，不用 W 即有
$$
 \boxed{\quad
 \liminf_{\rm box}\Pr\!\left\{
    \inf_{u:\ u|_F=0} A_R E(v_R-u)
           \ge c_v\,D_R/\mathcal B_R \right\}\ge c_v .
 \quad}                                                            \tag{5}
$$
下确界可允许所有有限支撑实势。事实上在 $v$ 保持同号且绝对值至少 $\delta>0$ 的小深窗 $K_1$ 中，取试验测度 $\mu_x=\mathbf1_{R K_1}(x)\Lambda_x$，总质量记为 $M$。由轴向对数凸性和位置比较，$K_1$ 内跨面二点均与 $A_R$ 可比。故先固定 $R$，在充分大自由盒上有
$$
    \mathbb E M\gtrsim X_R,\qquad
    \mathbb E M^2\lesssim X_R^2,\qquad
    \mathbb E\langle\mu,G\mu\rangle\lesssim X_R\mathcal B_R .
$$
第一式用[触面份额的一阶式](../../sector/fold.md)，后两式用[二阶式 (8)](../../sector/residue/fold-moment.md)给出的 $\mathbb E\Lambda_x\Lambda_y\lesssim A_R^2+A_R G(x-y)$ 逐对求和。固定倍数内 $X,\mathcal B$ 均有倍增。于是以一致正概率有 $M\ge c X_R$ 且 $\langle\mu,G\mu\rangle\le C X_R\mathcal B_R$。对每个容许的 $u$ 用能量 Cauchy–Schwarz，
$$
     \delta^2 M^2\le \langle\mu,v_R-u\rangle^2
                     \le \langle\mu,G\mu\rangle E(v_R-u).
$$
这就给出 (5)。

[转折列](scale.md)满足 $g(R)\gtrsim A_R$。因为 $S_{4R}-S_{2R}\gtrsim X_R$，而 $Q_{\epsilon R}$ 对该差的贡献至多 $C\epsilon^2 X_R$。先取固定小 $\epsilon>0$，对余下各点用轴向上界，再对高斯权求和，得 $g(\lfloor\epsilon R\rfloor)\gtrsim A_R$。结合 $g(\lfloor\epsilon R/2\rfloor)\lesssim_\epsilon A_R$，按轴向对数凸性向外推即可。

例如在 W 下额外假设所有大半径上 $D_R\asymp(\log R)^b$，$b\ge0$ 固定。此时 $X_s/X_R\lesssim (s/R)^{3/2}$ 给 $g(R)\asymp A_R$，逐壳求和得 $\mathcal B_R\asymp D_R\log R$。这时对每个固定非负非零的上述 $v$，(1) 的上界在全部半径上成立，因为所用的幂次比较和[选壳估计 (6)](scale.md)在全部二进半径上都成立，一般半径取 $L=\lfloor\log_2 R\rfloor$ 并用倍增即可。(5) 给出匹配的正概率下界。即便按 $v$ 特别选择删点后势，归一化平均代价在这个附加假设下也是 $1/\log R$ 量级。
