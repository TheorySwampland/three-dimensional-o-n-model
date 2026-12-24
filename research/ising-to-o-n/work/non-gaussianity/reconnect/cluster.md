# 用一色团簇把一访的平方传到同一条桥的两访

**研究推导，待复核。** 任意有限零场铁磁球面图，固定有限整数 $N\ge3$。允许各点有确定的非负半径，所有标签都含实际半径。写
$$
    X=\sqrt2\,s^1,\qquad Y=\sqrt2\,s^2,\qquad Z=\sqrt2\,s^3,
       \qquad z=(Y+\mathrm i Z)/\sqrt2 .
$$
记 $V(a,b)=\langle z_a\bar z_b\rangle=\langle X_a X_b\rangle$，$\mu_{ab}$、$\Pi$ 取[实际时间](../traceaxis/active.md#普通链的绝对时间)的规范，单条普通桥质量为 $V(a,b)$。给定非负表 $\lambda$，$T(\lambda)=\sum_i\lambda_i T_i$。

## 结论

取 $W,f\ge0$。令
$$
 \begin{aligned}
      A&=\tfrac12\sum_i\lambda_i\langle z_i^2\bar z_f\bar z_W\rangle
                                      =\int T(\lambda)\,d\mu_{fW},\\
      B&=\tfrac12\sum_{i,j}\lambda_i\lambda_j
                                    \langle z_i^2\bar z_j^2\rangle,\\
      D&=\tfrac12\int T(\lambda)^2\,d\mu_{WW} .
 \end{aligned}
$$
有
$$
       \boxed{\qquad
           A^4\le 12\, V(f,f)^2 V(W,W)\, B D .
          \qquad}                                                   \tag{1}
$$
若 $f$ 带号，第一行路径量按端点系数线性延拓，(1) 右侧的 $3V(f,f)^2$ 改用 $\langle X_f^4\rangle$，或改用 $3V(|f|,|f|)^2$。这里 $D$ 保留同一条真实桥的两个访问时刻。所有量均为固定有限次自旋矩，故 (1) 沿局部热力学极限保留。

## 固定半径的两窗双角比较

先在任意固定半径 $\rho_i$ 的零场铁磁 XY 图上取 $z_i=\rho_i e^{\mathrm i\theta_i}$，$Y,Z$ 对应两个实色，仍含 $\sqrt2$。普通二点仍记为 $V$。对任意非负窗 $F,W$，
$$
  \boxed{\qquad
      V(F,W)^4\le 4 V(F,F)V(W,W)\langle Y_FY_W Z_F Z_W\rangle .
        \qquad}                                                     \tag{2}
$$
确实用[两份角度](../elliptic/forecast/gram.md#两份角度)的整数荷 Fourier 矩 $C(P)$，有
$$
            C(P)^2 C(Q)^2\le C(P+Q) C(P-Q).
$$
这是把两副本的角写成 $\phi+\psi,\phi-\psi$，再将每条边作用 $\exp(2J_{ij}\rho_i\rho_j\cos\phi_{ij}\cos\psi_{ij})$ 展开为相同实函数的张量平方后应用 Cauchy 得到的。取 $P=i-w,\ Q=j-w'$，开根后乘 $F_i F_j W_w W_{w'} \rho_i\rho_j\rho_w\rho_{w'}$，在四个位置上求和并用 Cauchy，得
$$
         V(F,W)^4\le \langle z_F^2\bar z_W^2\rangle
                               \langle |z_F|^2 |z_W|^2\rangle .
$$
第一项等于 $2\langle Y_F Y_W Z_F Z_W\rangle$，按两实色的旋转不变性或普通配对即可。第二项至多 $2V(F,F)V(W,W)$，由 Cauchy 和[同号磁矩上界](../../phase-diagram/charge.md)给出。各点重合时仍保留全部半径因子。

## 三个量用同一份团簇

在原球面图上，三份量也可以写成
$$
 \begin{aligned}
        A&=\sum_i\lambda_i\langle X_i X_f Y_i Y_W\rangle ,\\
        B&=\sum_{i,j}\lambda_i\lambda_j
                           \langle X_i X_j Y_i Y_j\rangle ,\\
        D&=\sum_{i,j}\lambda_i\lambda_j
                           \langle X_i X_j Y_i Y_W Z_j Z_W\rangle .
 \end{aligned}                                                       \tag{3}
$$
前两行用同号两腿的平面旋转。第三行的三个不同实色强制三条指定桥 $W\to i,\ i\to j,\ j\to W$。按[两次时间切口](../replica/pencil.md#指定接线与时间)接回同一条 $W\to W$ 桥，依次读到 $i,j$。按 $\lambda_i\lambda_j$ 求和即为时间平方的一半。包括 $i=j$，同一次停留内两个切口的积分也保留。若 $N>3$，这些读数仍只用同三根轴。

现在给定全部 $|X_i|$ 及第四轴至第 $N$ 轴的全部坐标。条件下 $X$ 的符号为 Ising，边强度 $J_{ij}|X_i X_j|/2$，且独立于 $Y,Z$ 的零场平面图。后者是 (2) 所用的 XY 图，半径平方是 $|s_i|^2-X_i^2/2-\sum_{a\ge4}(s_i^a)^2$。将 Ising 符号按 Fortuin–Kasteleyn 团簇展开。具体对每条强度 $u$ 的符号边写
$$
         e^{u\sigma_i\sigma_j}
           =e^{-u}[1+(e^{2u}-1)\mathbf1_{\{\sigma_i=\sigma_j\}}].
$$
展开选边，给定选中的边后，每个连通块 $c$ 只留一个独立等概正负号。孤立点也列为一块。以 $\mathbb E$ 表对所给全部坐标和这份团簇划分的平均，帽号为余下平面图的期望及普通二点。对每块置
$$
           F_c(i)=\lambda_i |X_i|\mathbf1_{\{i\in c\}},\qquad
                    w_c=\sum_{i\in c} f_i |X_i| .
$$
每个 $F_c$ 非负。将独立的块符号平均，由 (3) 恰有
$$
 \begin{aligned}
         A&=\mathbb E\sum_c w_c\widehat V(F_c,W),\\
         B&=\mathbb E\sum_c \widehat V(F_c,F_c),\\
         D&=\mathbb E\sum_c \widehat{\langle Y_{F_c}Y_W Z_{F_c} Z_W\rangle}.
 \end{aligned}                                                       \tag{4}
$$
尤其第三行使用**同一块**的两枚 $F_c$。这正是 (2) 得以使用而不损失逐点半径偏置的原因。

对 (4) 的第一行逐块应用 (2)，再对 $\mathbb E\sum_c$ 用指数 $4,4,2$ 的 Hölder，
$$
    |A|\le 4^{1/4} B^{1/4} D^{1/4}
                    \left(\mathbb E\sum_c w_c^2
                                       \sqrt{\widehat V(W,W)}\right)^{1/2}.
$$
给定上述团簇及坐标后，$\sum_c w_c^2$ 正是 $X_f^2$ 的条件均值。故由条件 Jensen 及 Cauchy，
$$
   \left(\mathbb E\sum_c w_c^2\sqrt{\widehat V(W,W)}\right)^2
                    \le \langle X_f^4\rangle V(W,W).
$$
由[实色矩比较](../../continuity/real-wick.md)知 $\langle X_f^4\rangle\le3 V(f,f)^2$ 于 $f\ge0$，故得 (1)。$f$ 带号时，实色偶矩逐项非负给 $\langle X_f^4\rangle\le\langle X_{|f|}^4\rangle$，故有前述带号版本。
