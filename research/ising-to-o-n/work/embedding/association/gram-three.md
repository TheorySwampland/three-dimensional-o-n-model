# 三个顶点的圆盘联合对数凹性

对[抽出额外方向的多项式 (2)](gram-path.md#普通路和无向匹配)，若顶点数至多三，则 $\Phi(v,q)$ 在 $q>|v|^2$ 联合对数凹。由[自适应实现](gram-path.md#自适应实现)，完全正协方差下对应的有限高斯径向矩也有同一性质。这里限制计算全部顶点，使用克隆时计克隆后的总数。

先把各 $c_i$ 归一为一，只需证明恰有三个顶点。较少点数也可补孤立点，赋予趋于无穷的实单点场，除去它的平方后取极限。

## 三阶行列式

取一个复反对称矩阵 $B$ 满足 $B_{ij}^2=Q_{ij}$，例如上三角任取平方根，下三角取其负。置
$$
     A=\operatorname{diag}(a_1,a_2,a_3)+B,\qquad
     R_i=C_{jk}-|Q_{jk}|\ge0,\quad \{i,j,k\}=\{1,2,3\}.
$$
对二阶 Hermitian 矩阵
$G=\begin{pmatrix}u&v\\\bar v&q\end{pmatrix}$，定义
$$
 \begin{aligned}
    M(G)&=u A^*A+v A^*+\bar v A+q I,\\
    L(G)&=2\sum_i R_i M(G)_{ii}
                                 +2u\sum_{i<j}R_i R_j,\\
    F(G)&=\det M(G)+(\det G)L(G).
 \end{aligned}                                                          \tag{1}
$$
$M$ 是从半正定锥到半正定锥的线性映射，由将 $G\otimes I$ 用列算子 $(A,I)^{\mathsf T}$ 作合同得到。$F$ 是三次齐次实多项式。

在 $u=1$ 处，令 $A_v=A+vI,\ \eta=q-|v|^2$，则 $M=A_v^*A_v+\eta I$，并且
$$
                              \Phi(v,q)=F(G).                           \tag{2}
$$
为核对，写 $z_i=a_i+v$。先取 $C_{ij}=|Q_{ij}|$。此时
$\det A_v=z_1z_2z_3+z_1Q_{23}+z_2Q_{13}+z_3Q_{12}$，恰为无向匹配总权。$\det M$ 中 $\eta$ 的系数为 $A_v$ 所有二阶子式的模平方之和。主子式给出 $\sum_{i<j}|z_i z_j+Q_{ij}|^2$，其余子式按转置配对，每对给出
$$
                   2|Q_{ij}|\,|z_k|^2+2|Q_{ik}Q_{jk}|.
$$
这分别计一条指定的单点路、一步路、两步路。$\eta^2$ 的系数为
$\sum_i |z_i|^2+2\sum_{i<j}|Q_{ij}|$，$\eta^3$ 的系数为一，也与抽路公式相同。现在只对指定路的边权把 $|Q_{jk}|$ 换成 $C_{jk}=|Q_{jk}|+R_i$。一步路和两步路新增的量，加上一步路和单点路同时出现时的增量，合计恰为 $\eta L(G)$。这就证明 (2)。

## 秩一边界的 Hessian

证明对每个秩一半正定 $G$，$F$ 在该点的 Hessian 至多有一个正特征值。只须在
$G_0=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ 证明，且可假设 $A$ 可逆与 $R_i>0$。确实，由齐次性和连续性只需处理 $u=1$ 的秩一矩阵。以 $v=v_0,\ q=|v_0|^2$ 为基点，先把 $A$ 换成 $A+v_0 I$，相应的坐标变换为
$$
     (u,v,q)\longmapsto
        (u,v-u v_0,q-2\operatorname{Re}(\bar v_0 v)+u|v_0|^2).
$$
它是保行列式的可逆线性变换。其余约束也可由小扰动再取极限。

写 $F_0=|\det A|^2,\ T=A^{-1}$，定义
$$
 U=\frac{2}{F_0} A\operatorname{diag}(R_i)A^*,\qquad
 p=\frac{2}{F_0}\sum_{i<j}R_iR_j,\qquad l=\operatorname{tr}U+p .
$$
取方向 $D=\begin{pmatrix}s&z\\\bar z&b\end{pmatrix}$，令
$$
      h=sI+z T+\bar z T^*+b T^* T,\qquad
      N=\bar z I+b T,\qquad X=N^*N .
$$
则 $M(D)=A^* h A$，$L(D)/F_0=\operatorname{tr}(Uh)+ps$，且
$$
 \begin{aligned}
 F'(G_0)[D]/F_0&=\operatorname{tr}h+b l,\\
 F''(G_0)[D,D]/F_0
   &=(\operatorname{tr}h)^2-\operatorname{tr}(h^2)
      +2b(\operatorname{tr}(Uh)+ps)+2(sb-|z|^2)l .
 \end{aligned}                                                          \tag{3}
$$
只须在 $\operatorname{tr}h+b l=0$ 的超平面上证明第二式非正。可先取 $b\ne0$，因为调整 $s$ 即可在该超平面上逼近 $b=0$ 的情形。

记
$$
    V=b^2 U,\quad P=b^2p,\quad t=\operatorname{tr}V,\quad
    J=t+P,\qquad d=\operatorname{tr}X,\quad
    y=\operatorname{tr}(X-d I/3)^2,\quad x=\lambda_{\max}(X).
$$
利用 $b h=X-(|z|^2-sb)I$ 及 $|z|^2-sb=(d+J)/3$，在此超平面上 (3) 化为
$$
  -b^2 F''(G_0)[D,D]/F_0
       =y+\tfrac43 Jd+\tfrac23 J^2-2\operatorname{tr}(VX)-2P|z|^2 .     \tag{4}
$$

### 伴随矩阵的估计

置 $r=\operatorname{tr}(\operatorname{adj}V)
       =(t^2-\operatorname{tr}V^2)/2$。由 $V$ 的定义直接取伴随矩阵有
$$
                P=\frac{1}{2b^2}
                    \operatorname{tr}\big((\operatorname{adj} V) A A^*\big).
$$
具体而言，$\operatorname{adj}V=(4b^4/F_0)T^*
\operatorname{diag}(R_jR_k)_{i=1}^3 T$，对角元中 $j,k$ 是 $i$ 以外的两点。若 $|z|>\sqrt x$，由 $\|N\|=\sqrt x$ 知 $|b|$ 乘 $T$ 的最小奇异值至少为 $|z|-\sqrt x$。故 $\|A\|\le |b|/(|z|-\sqrt x)$，于是 $P(|z|-\sqrt x)^2\le r/2$。这就给出对所有 $z$ 都成立的
$$
                  P|z|^2\le P x+\sqrt{2Prx}+r/2.                      \tag{5}
$$

把 $V,X$ 的无迹部分作 Cauchy–Schwarz，并用
$x\le d/3+\sqrt{2y/3}$，即最大特征值对应的秩一投影的无迹部分有平方范数 $2/3$，得到
$$
 \begin{aligned}
 \operatorname{tr}(VX)+P x &\le Jd/3+\alpha\sqrt y,\\
 \alpha&=\sqrt{2t^2/3-2r}+P\sqrt{2/3},\\
 \alpha^2&\le J\big(2J/3-2r/t\big).
 \end{aligned}                                                          \tag{6}
$$
末行对两项分别以 $t,P$ 加权作 Cauchy–Schwarz。由 (4)–(6) 以及 $0\le x\le d$，
$$
 \begin{aligned}
 -b^2 F''(G_0)[D,D]/F_0
   &\ge y-2\alpha\sqrt y +\tfrac23 J d-2\sqrt{2Prd}+\tfrac23 J^2-r\\
   &\ge -\alpha^2-3Pr/J+\tfrac23 J^2-r\\
   &\ge r\left(\frac{2J}{t}-1-\frac{3P}{J}\right)
     =r\,\frac{t^2+2P^2}{tJ}\ge0 .
 \end{aligned}
$$
这证明了边界的惯性条件。

## 三次型从边界到内部

记 $\mathcal P$ 为 $F$ 的对称三线性极化，归一为 $\mathcal P(G,G,G)=F(G)$。若三个输入都半正定，则 $\mathcal P$ 非负。事实上 $\det M$ 的极化有此性质，可对每个输入对应的 $M$ 展开为秩一矩阵之和，秩一项给出三阶行列式的模平方乘正系数。$\det G$ 的极化同理，$L$ 也在锥上非负。

先保留 $R_i>0$。取任意正定 $G$，写为若干个两两不共线且张成全部 Hermitian 空间的秩一半正定矩阵 $E_i$ 的和。例如在单位矩阵处取标准正交基、$(1,\pm1)/\sqrt2$ 和 $(1,\pm\mathrm i)/\sqrt2$ 三组基的六个秩一投影，各除以三，再用 $G^{1/2}$ 作合同。令
$$
    B_{ij}=\mathcal P(E_i,E_j,G),\qquad
        w_i=\sum_j B_{ij}=\mathcal P(E_i,G,G).
$$
非对角元严格正，这是因为 $\det G$ 的极化在两端不同的秩一射线上严格正，而 $L(G)>0$。故 $w_i>0$。

由边界结论，$\mathcal P(E_i,\cdot,\cdot)$ 至多有一个正方向。在这个型下 $G$ 的平方严格正，于是
$$
               \mathcal P(E_i,D,D)
                 \le \mathcal P(E_i,D,G)^2/w_i .
$$
写 $D=\sum b_j E_j$，对 $i$ 求和，得 $B\preceq B\operatorname{diag}(w)^{-1} B$。因此
$\operatorname{diag}(w)^{-1/2}B\operatorname{diag}(w)^{-1/2}$
的每个特征值都满足 $\lambda\le\lambda^2$。该矩阵相似于不可约随机矩阵，故正特征值只能是一，且为单根。由张成性，$\mathcal P(G,\cdot,\cdot)$ 至多有一个正方向。令 $R_i$ 取极限，就去掉了严格正的限制。

最后 $F(G)>0$，因而可用同样的正交分解得到
$\mathcal P(G,D,D)\le \mathcal P(G,D,G)^2/F(G)$。对 $F^{1/3}$ 求二阶导数即知其在正定锥内凹，特别 $F$ 对数凹。由 (2) 限制到 $u=1$ 即为所需结论。

这里使用了三个顶点的具体代数性质。四个或更多顶点时，$\det A_v$ 会含有偶长度圈的项，不再自动等于无向匹配总权。
