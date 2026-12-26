# 将放大偏移的角配分从有利半径表移到另一张表

**研究推导，待复核。** 采用[带噪声的副本](skew.md)的全部记号。$n$ 为体积，$D$ 是两个平面外的共同资料，$d_i$ 是两张平面半径平方之和。给定这些资料，只在第一张平面的条件角图中使用
$$
         F(w)=\log Z_{\rm XY}(w),\qquad
         F_u(w)=\log Z_{\rm XY}(w,u),\qquad a_u=F_u-F.
$$
$w$ 表示**平方半径**，键强为 $\beta\sqrt{w_iw_j}$。以 $\mu$ 表示无偏移时 $w,D$ 的联合律，令
$$
                    g_n(u)=n^{-1}\log\mu e^{a_u(w)} .
$$
以下固定常数 $p>1$，此处 $p$ 不表示条件密度。所有估计先取 $t$ 充分小，再取各偶周期充分大。$0<u\le1/(2p)$ 可以随 $t$ 变动。

## 结论

取[保序实验](heat.md#结论)的 $X\ge Y$ 及[例外位置](velocity.md#端点的坐标)
$$
              B=\{i:X_i-Y_i\ge h\ \text{或}\ X_i>2Y_i\}.
$$
$w^B$ 表示在 $B$ 上将 $w_i$ 改成 $d_i$，其余不变。则任取固定 $\epsilon>0$ 有
$$
   \boxed{\quad
       \frac1n\mathbb E[a_u(X)-a_u(Y^B)]
               \le \epsilon\,g_n(2pu)+C_{\epsilon,p}\,t^{0.401}.
          \quad}                                                    \tag{1}
$$
这里两份记录的边缘都只用了小偏移 $t$，而被转移的对数配分用的是 $u$。特别允许 $u\asymp t^{0.2002}$。

## 例外位置与费用

对固定集合 $B$，改用测试
$$
                A_u^B(w)=F_u(w^B)-F(w).
$$
它与 $a_u(w^B)$ 相差 $F(w^B)-F(w)\in[0,C|B|]$，由[普通角配分的 Lipschitz 界](../center/exchange.md#半径平方的单纯形)和普通到访数非负性。保留原分母 $F(w)$ 的用处是使相对熵中的同一项精确消去。对 $i\notin B$ 有
$$
               0\le\partial_i A_u^B(w)
                       \le \partial_i F_u(w^B).
$$
事实上偏移增量逐点不减，普通 $F$ 的各异点混合导数非负。对 $i\in B$，偏导为 $-\partial_i F(w)$，一致有界。

对 $v=u,2u$，
$$
        \log\mu e^{A_v^B}\le n g_n(pv)/p+C_p |B|.                    \tag{2}
$$
给定 $D,w_{B^c}$ 后，$\mu$ 中 $w_i\ge d_i/2$ 对所有 $i\in B$ 同时成立的概率至少 $e^{-C|B|}$。这是在乘积均匀先验上用 $F(w)+F(d-w)$ 的 Lipschitz 界。在这一事件上，按[角配分的 Hölder 比较](../center/exchange.md#角配分的交换)有 $a_v(w^B)\le a_{pv}(w)/p+C_p|B|$。因 $a_v(w^B)$ 只读给定的资料，先作条件积分，再用 $1/p$ 次幂的凹性得 (2)。

在 $W_s=X-s\delta$ 上用 $B$ 的实际联合律。给定 $B$ 用 (2) 作熵变分，条件熵的平均至多为原熵加 $H(B)$，由[直段熵和例外费用](velocity.md)得到
$$
       n^{-1}\mathbb E a_{2u}(W_s^B)
                   \le C_p [g_n(2pu)+t^{0.4028}]
                       =:C_p Q_n .                                 \tag{3}
$$
常数 $C_p$ 可另行放大，以下 $Q_n=g_n(2pu)+t^{0.4028}$。

记 $N_i(w,u)$ 为该**固定表**的偏移箭头律在 $i$ 的入箭头数均值，随机计数另用 $N_i$。其偏移律相对于普通箭头律的熵为 $u\partial_u a_u-a_u\le a_{2u}$。对任意 $K\ge1$ 及任意表，按[到访尾的熵试验](slope.md#访问数和小半径)有
$$
    \sum_i \mathbb E_{w,u}[N_i\mathbf1_{\{N_i>K\}}]
                         \le C [a_{2u}(w)+n e^{-K}].                 \tag{4}
$$
这里只需普通角图中把部分点的入射键每端放大 $e$ 倍的对数费用至多为点数乘常数，对任一 $w_i\le1$ 都成立。还有对 $0\le l_i\le1$ 和任意固定 $M>0$，
$$
        \sum_i l_i N_i(w,u)
                   \le M^{-1} a_{2u}(w)+ C_M\sum_i l_i w_i.         \tag{5}
$$
因为普通律关于 $M\sum l_i N_i$ 的对数矩母函数恰是半径平方从 $w_i$ 改为 $w_i e^{M l_i}$ 的普通对数配分差，在所用有界区间上仍可逐点使用同一 Lipschitz 界。

## 在副本上测试偏移的切平面

写
$$
          G_i(w,B)=
             \mathbf1_{\{i\notin B\}}\varphi_i(w_i)
                                          \partial_i A_u^B(w).
$$
这是非负表，只使用 $z$ 坐标下梯度的非负部分，且
$$
               G_i(w,B)\le C b^{-1}N_i(w^B,u).
$$
对[两种副本实验](skew.md#三组读数)的任一种，用其变换 (2)，以 $d_i^0$ 表示第零份的**坐标位移**。则
$$
   \boxed{\qquad
        \frac1n\int_{I_t}\mathbb E_\Pi
                  \sum_i G_i(W^0,B)\,d_i^0\,ds
                 \le C_p [g_n(2pu)+t^{0.4023}].
          \qquad}                                                   \tag{6}
$$
注意 $d_i^0$ 不指四轴的半径平方。

为证 (6)，用 $\Pi'=\mathcal T_\#\Pi$。因 $\Pi_0$ 的第零份联合边缘为 $\mu$ 且与 $B$ 独立，在每个固定 $B$ 上用 (2) 得
$$
       \mathbb E_{\Pi'} A_u^B(W^0)-D(\Pi'\Vert\Pi_0)
                       \le n g_n(pu)/p+C_p\mathbb E|B| .
$$
现在把变换公式代入左侧。仍以 $H$ 表示[副本熵计算](skew.md#熵的费用)中参考密度的对数，略去不含表的部分。左侧准确等于
$$
    \mathbb E_\Pi A_u^B(W^0)-D(\Pi\Vert\Pi_0)
      +\mathbb E_\Pi\big[
           (H+A_u^B)(\mathbf z+d)-(H+A_u^B)(\mathbf z)
                              +\log\det D_{\mathbf z}\mathcal T\big].
$$
这里 $A_u^B$ 只作用于第零份。$H+A_u^B$ 中把第零份的 $F(w)$ 换成 $F_u(w^B)$。对后者以 $\log w_i$ 为自然参数用凸性，再将 $\log w_i(z_i+d_i^0)$ 按 $z_i$ 作二阶下界，得到线性项之外的损失至多为
$$
                 C b^{-2}\sum_{i\notin B}
                                 N_i((W^0)^B,u)\,(d_i^0)^2 .
$$
其余各项仍按该文 (4) 至 (6) 的证明处理。线性项及行列式的一阶项之和是
$$
            -L_s+\mathbb E_\Pi\sum_i G_i(W^0,B)d_i^0
                          +O(\sqrt R\,h\,\mathbb E|B|).
$$
误差来自 $B$ 内有界偏导。由该文反向小步的计算，$L_s\le D(\Pi\Vert\Pi_0)/\ell_s+\ell_s E_s$，按 $s$ 积分除以 $n$ 后至多 $C t^{0.4024}$。这一步没有分开估计 $F(w)$ 在位移后的凸性余项。

对新增的二阶损失，在 (4) 用 $K=t^{-0.0001}$。普通部分的积分除以 $n$ 至多为 $C K b^{-2} R t^{0.4356}$，幂为 $0.4053$。次数尾部用 $|d_i^0|\le C\sqrt R\,h$ 和 (3)、(4)，积分除以 $n$ 后至多为
$$
             C_p R(h/b)^2 [Q_n+e^{-K}]\le C_p t^{0.0008} Q_n .
$$
由于 $A_u^B\ge0$，且 $4g_n(pu)\le g_n(2pu)$，代入全部估计便得 (6)。最后一条倍乘来自[条件圆周的二次比较](../center/exchange.md#半径平方的单纯形)及 Jensen。

## 相邻尺度相减

现在定义
$$
 \begin{aligned}
   L_*&=\frac1n\int_{I_t}\mathbb E
                   [G(W_s,B)\cdot v_s(W_s)]\,ds,\\
   L_j&=\frac1n\int_{I_t}\mathbb E
           [G(W_s,B)\cdot \mathbb E(v_s(W_s)\mid
                          W_s+\sigma_j G',D)]\,ds .
 \end{aligned}
$$
$G'$ 是标准独立高斯，$0\le j\le J$。这里同名的内层条件期望**不**给定 $B$。所有 $L$ 均非负。按[第零份的位移式 (3)](skew.md#矩阵)，读数 $G$ 与每个新速度的乘积平均恰好给出相应的 $L_j$。故 (6) 对起始实验给
$$
       \sqrt R\, L_0\le C_p[g_n(2pu)+t^{0.4023}]+C L_* .
$$
对各个增量实验给
$$
       \sqrt R\, (L_{j+1}-L_j)
            \le C_p[g_n(2pu)+t^{0.4023}]
                                  +C(L_*+L_{j+1}+L_j).
$$
确实只需对带 $\epsilon_s$ 的对称项取绝对值，再用非负性；反对称项的正系数为 $a\|P e_0\|/\sqrt2$ 乘 $\sqrt R$，与 $s$ 无关并离零有界。设 $L_{\max}=\max_{j\le J}L_j$。将起始式及增量式累加至达到最大值的指标，因 $J+1=O(\log(2/t))$，得到
$$
       L_{\max}\le\frac{C_p(J+1)}{\sqrt R}
                      [g_n(2pu)+t^{0.4023}+L_*].
$$

在最后一个尺度把 $L_J$ 换成 $L_*$。对 $G_i$ 的上述估计仍用 $K=t^{-0.0001}$ 分到访数。普通部分由[速度的观测误差 (2)](velocity.md#端点的坐标)和 Cauchy 至多付 $C K\sigma_J/b$。其余按 (3)、(4) 和速度逐点至多 $2h$，至多付 $C_p(h/b)[Q_n+e^{-K}]$。因 $\sigma_J\le t^4$，这给
$$
     L_*\le o_{t\downarrow0}(1)\,g_n(2pu)+C_p t^{0.4022}.             \tag{7}
$$

## 补回单点端部

沿 $W_s$ 对 $A_u^B$ 求导，比较从 $X$ 到 $Y$ 的下降量。$B$ 上的导数给非正贡献。在 $B$ 外，$V_i=\delta_i$，$W_{s,i}\ge X_i/2$，故 $\delta_i/W_{s,i}\le1$。在 $I_t$ 上分别保留 $\varphi_i^2$ 和 $1-\varphi_i^2$ 两部分。第一部分正是 (7)。第二部分用 (5)，取
$$
          l_i=\mathbf1_{\{i\notin B\}}
                    \frac{\delta_i}{W_{s,i}}
                           (1-\varphi_i(W_{s,i})^2),\qquad w=W_s^B.
$$
由[例外与端点 (3)](velocity.md#端点的坐标)及 (3)，每体积只付 $C_p Q_n/M+C_M t^{0.4011}$。$I_t$ 外两小段取 $l_i=1$ 和 $M=1$，每体积费用为 $O(t^2)$，因 $g_n(2pu)$ 有界。先使 $M$ 充分大，再使 $t$ 足够小。由 $a_u(X)\le A_u^B(X)$ 及 $A_u^B(Y)\le a_u(Y^B)+C|B|$，即得 (1)。
