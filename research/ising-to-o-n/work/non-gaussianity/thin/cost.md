# 任意增长上指数下的转折列修正

**研究稿，待复核。** 三维零场最近邻铁磁 XY，取自由磁化率阈值 $\beta_\chi$ 的全格自由态，假设 W，即按方差定标的磁场每个标度子列极限的四点均满足 Wick 分解。采用[纪录缺口](jump.md)中的 $G,K,X_R,A_R$，另置
$$
 D_R=X_R^2/R^3,\qquad \mathcal B_R=\sum_{Q_R}G^2,\qquad
 S_R=\sum_{x\in\mathbb Z^3} G(x) e^{-|x|_2^2/(2R^2)}.
$$
对过点镜面 $\{x_1=0\}$ 作[单份真空折叠](../../sector/fold.md)。令 $F$ 为触面迹访问的原始点集，$K_0$ 是正半空间中的固定紧长方体。对有限点集 $A$，用全格 $G$ 定义的正容量为
$$
 C_+(A)=\left(\inf_{\mu\ge0,\ \mu(A)=1,\ \operatorname{supp}\mu\subset A}
                       \langle\mu,G\mu\rangle\right)^{-1},
 \qquad C_+(\varnothing)=0 .
$$
涉及 $F$ 时先固定 $R$ 对反射对称自由盒穷竭取上极限。

## 结论

仅在 W 下，对全部半径有
$$
           \limsup_{\rm box}\mathbb E C_+(F\cap RK_0)
                              =o\big(X_R/\log R\big).               \tag{0}
$$
这加强了[无偏容量估计 (1)](../hole/cost.md)的对数幂次。归一到逆能量的尺度还要将 (0) 中按 $X_R$ 计算的比值乘上 $D_R$。

另假定
$$
          \liminf_{R\to\infty}\frac{D_R}{(\log R)^{b_0}}<\infty
                              \quad\text{对某个有限的 }b_0.         \tag{1}
$$
则有一列二进 $R\to\infty$ 满足
$$
       \limsup\frac{S_{2R}}{S_R}\le\sqrt8,\qquad
       \liminf\frac{S_{4R}}{S_{2R}}\ge\sqrt8,\qquad
       D_R/\mathcal B_R\lesssim 1/\log R ,
$$
且在同一列上
$$
 \boxed{\quad
          A_R\limsup_{\rm box}\mathbb E C_+(F\cap RK_0)
                   \ \lesssim_{K_0,b_0}\ \frac{1}{\log R} .
 \quad}                                                            \tag{2}
$$
与[纪录稀疏条件](../hole/profile.md)相比，不再额外假定普通二点和的上指数范围或每段下降纪录的数量。保留了[逐段分摊](../hole/layer.md)在上指数恰为 $3/2$ 时的完整对数节省。

[非负纠正](../../large-charge/boxcapacity.md)遂对每个非负 $v\in C_c^\infty(\operatorname{int}K_0)$ 给出 $0\le u\le v_R$ 支在 $RK_0\setminus F$，且
$$
                  A_R\limsup_{\rm box}\mathbb E E(v_R-u)=o(1).
$$
这给出[正源障碍 (14)](../../large-charge/positiveobstacle.md#与随机删点的关系)，在 (1) 下剩下同文 (15) 的延拓损失。这里没有证明 (1) 或排除延拓反例。

## 段的宽度和试验次数

取 $b>\max(b_0,0)$，按[转折列的选择](../hole/profile.md#不预设上指数时的纪录稀疏障碍)，已有结论中两个相邻放大比和泡图条件，并且沿所选 $R=2^L$ 有
$$
        D_R\lesssim L^b,\qquad D_{2^i}\gtrsim D_R(i/L)^b
                                \quad(1\le i\le L).                 \tag{3}
$$
这一步只用 (1)、位置比较与临界折叠下界。

固定 $D>4b+12$。取 $m$ 足够大，令 $C_m=C_*m$ 为[剩余权 (1)](weight.md)中的整数，$B=4096 C_m$。用[条件试验 (2)](trial.md)时将该文的主项系数放大到 $m^{-3D}$，于是可同时要求
$$
                         q=2m^{-3D}<B^{-2D}.
$$
由此固定所需尺度间距 $d$ 和低分门槛 $\theta$，令 $\ell=\max(1,\lceil\log_2 d\rceil)$。这是使用任意多项式精度的原因，不能先选一个依赖 $m$ 的误差再假设同一个 $m$ 有效。

取
$$
 J_1=\lceil\sqrt L\rceil,\qquad J_{j+1}=B J_j,\qquad
                       C_m J_s\le L/128<C_m J_{s+1}.
$$
第 $j$ 段取下降纪录 $I_j=\mathcal R\cap[J_j,C_m J_j]$。$J_s\asymp L$，常数可依上述固定参数。由 (3) 与[剩余权估计](weight.md)有
$$
 \min_{\substack{T\subset I_j\\\#T\le m-1}}
    \sum_{\substack{i\in I_j\\ |i-t|\ge\ell\ \forall t\in T}}D_{2^i}
    \ \ge\ c_m\,D_R J_j(J_j/L)^b=:V_j^*.               \tag{4}
$$
取充分大的 $L$，这对所有段同时成立，因为首段 $J_1$ 趋于无穷。

## 将条件失败传到均衡测度

取内区点 $z\in RK_0$，使其距边界至少 $5R^{1/31}+2$。以 $\Lambda_z$ 偏置，在第 $j$ 段将两根腿读至距根 $2^{8 C_m J_j}$ 的首次截断。若某 $i\in I_j$ 所在环带的前缀份额达到 $\theta X_{2^i}$，则称 $i$ 成功。记 $E_j$ 为该段成功指标总权低于 $V_j^*/(2m)$。段内按[去掉少数纪录邻域的抽样](../hole/profile.md#允许去掉少数纪录邻域)每次按剩余权正比选一个纪录，再禁止其半径 $\ell-1$ 邻域，直至抽满 $m$ 个。由 (4)，给定 $E_j$ 时抽出的全部指标都失败的概率至少一半。将所选 $m$ 个指标排序，可用[条件试验 (2)](trial.md)，因为共同截断只会增加份额。对 $0\le f\le1$ 取此前各段失败的交事件，读区半径不超过 $2^{8C_m J_{j-1}}+2\le 2^{J_j/64}$，外端高度与 $R$ 同阶，所选半径满足该文的绝对范围。故
$$
                    \mathbb E_*[f\,;E_j]\le q\mathbb E_* f+C J_j^{-D}.
$$
在任意连续末尾 $k$ 段上依次使用，全部失败的根概率至多 $q^k+C L^{-D}$。这里用 $J_s\asymp L$ 和 $q B^D<1$ 求几何级数。

写 $A=F\cap RK_0$，定义
$$
 U_j^a(x)=\sum_{i\in I_j}g(32\cdot2^i)
                   |A\cap(x+Q_{a2^i})|\quad (a=3,4),\qquad
 T_j=c V_j^* .
$$
每个成功指标贡献至少 $c' D_{2^i}$，因为每点份额至多一且下降纪录有 $g(32\cdot2^i)\gtrsim A_{2^i}$。选 $c$ 充分小，根处 $U_j^3<T_j$ 蕴含 $E_j$。按[逐段分摊 (2)–(4)](../hole/layer.md)，在原真空下，$A$ 中末尾 $k$ 段都满足 $U_j^3<T_j$ 的点数期望上极限至多
$$
                       C X_R(q^{k/2}+L^{-D/2}).
$$
这里用根处的度数二阶矩去偏，并将窄边带全部算作失败，边带的相对体积为负幂小阶。

确切地说，将总量 $C_+(A)$ 的均衡测度 $\lambda$ 按满足 $U_j^4(x)\ge T_j$ 的最大指标 $j$ 分组。组质量乘以 $T_j$ 至多为常数乘上面末尾 $s-j$ 段都不足的点数，因为每个被计入的邻点在各更大尺度相应的小盒都包含于原点的大盒，且均衡势在正支撑上等于一。[逐点收费的证明](../hole/layer.md#各处只付最大的成功段)只用各段间有足够大的间隔及段内 $g(32\cdot 2^i)\asymp A_{2^i}$，故适用于这里的 $B,C_m$。所有段都不足的组另用 $\lambda_x\le1$。因此乘回 $A_R$ 后有
$$
 \begin{aligned}
 A_R\limsup_{\rm box}\mathbb E C_+(A)
 &\le C D_R(q^{s/2}+L^{-D/2})
     + C\sum_{k=0}^{s-1}
           \frac{D_R}{T_{s-k}}(q^{k/2}+L^{-D/2})\\
 &\le C L^{b-D/2}
    + C\frac1L\sum_{k=0}^{s-1}
                      B^{(b+1)k}(q^{k/2}+L^{-D/2})
 \le C'\frac1L.
 \end{aligned}
$$
末两步用了 $B^s\asymp\sqrt L$、$q<B^{-2D}$ 及 (4)，证得 (2)。按支撑点分组是为覆盖总份额很小却可能承担大容量的集合。

## 全部半径

不使用 (1)，令 $L=\lfloor\log_2 R\rfloor$。给定 $1/2\le\alpha<1$、$M,b>0$，置
$$
 \begin{gathered}
         J_1=\lceil L^\alpha\rceil,\qquad
         Z_J=\inf_{i\ge J} 2^i g(2^i)\sum_{t=1}^{2^i} t g(t)
                       \longrightarrow\infty ,\\
         H_L= Z_{J_1}+
              \min_{J_1\le i\le L/128}(L/i)^bD_{2^i}.
 \end{gathered}
$$
则有
$$
 \boxed{\quad
 \frac{\limsup_{\rm box}\mathbb E C_+(F\cap RK_0)}{X_R}
          \ \lesssim_{\alpha,M,b,K_0}\ L^{-M}+\frac{1}{L H_L}.
 \quad}                                                            \tag{5}
$$
确实，取 $D>4(M+b+2)/(1-\alpha)$，按上文选择 $m,B,q$。从这里的 $J_1$ 起按同一倍率 $B$ 分段。各段仍有 $J_j\ge\sqrt L$，故仍可用条件试验。现在 $B^s\asymp L^{1-\alpha}$。[剩余权 (1)](weight.md)给 (4) 右端可用
$$
                         V_j^*=c_m J_j (J_j/L)^b H_L ,
$$
其中 $c_m$ 可依赖 $b$，因为 $i\ge J_j$，且 $Z_{J_j}\ge Z_{J_1}$。其余证明不变，最后直接除以 $X_R$，所得上界为
$$
    C(q^{s/2}+L^{-D/2})
     +\frac{C}{L H_L}\sum_{k=0}^{s-1}B^{(b+1)k}(q^{k/2}+L^{-D/2}).
$$
第一项至多 $C L^{-M}$，级数一致有界，得到 (5)。取 $M>1$ 即给出 (0)。

特别地，若 (1) 对每个固定 $b_0$ 都失败，则对每个固定 $M>0$，左边都是 $o((\log R)^{-M})$。这是因为从 $J_1$ 开始的全部 $D_{2^i}$ 都超过 $L$ 的任意给定幂次，可在 (5) 中也增加一次 $M$。这个结论仍是按 $X_R$ 计算的比值。乘回增长可能更快的 $D_R$ 时，尚未得到 (2)。
