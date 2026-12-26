# 固定垂直投影后以实际接触的一阶矩控制同号化熵

**研究推导，待复核。** 与[直接开割比较](contact.md)相同，先考虑有限图上两组指定端点 $P,M$，各组预先合并。边强 $0<t_a\le\beta$，允许重边、环边，零强边可删。记 $Z_+,Z_-$ 为同号及异号两份 Ising 配分。令 $\mathbb P_-$ 为异号时的开边边缘，$C_\omega$ 为一端在 $P$ 开簇、另一端在 $M$ 开簇的底边，必都关闭。将边按**任意**不同正整数编号 $l_a$，取
$$
         p_a=\tanh t_a,\qquad L_a=1+\log(1/p_a).
$$
则
$$
 \boxed{\quad
    \log\frac{Z_+}{Z_-}
       \le C_\beta\,\mathbb E_-
           \sum_{a\in C_\omega}p_a l_a\sum_{b:\,l_b\le l_a} L_b .
 \quad}                                                             \tag{1}
$$
这是一阶矩界，权重取决于边的次序。编号可在给定有限图及强度后选取。下文按三维格距根的次序取编号，从而每个固定位置的费用对外盒大小有一致上界。这里只在**给定全体垂直投影后**比较配分，尚须控制垂直投影本身的相对熵。

## 编号局部化的偶子图比较

先在任意有限图取 $q=2$ 的随机簇律
$$
       \phi(\omega)\propto 2^{k(\omega)}
                      \prod_{a\in\omega}\frac{2p_a}{1-p_a} .
$$
$k$ 计全部分量。若 $f$ 是事件的指示，记 $\nabla_a f(\omega)=f(\omega\cup\{a\})-f(\omega)$。以下有
$$
             \operatorname{Var}_\phi f
                      \le C\sum_a l_a p_a\,\phi|\nabla_a f| .        \tag{2}
$$

写 $p^I=\prod_{a\in I}p_a$，用 $\partial I$ 表示奇度点集，$Z_0=\sum_{\partial I=\varnothing}p^I$。先取权 $p^I/Z_0$ 的偶子图，再并上各边独立以概率 $p_a$ 加入的集合 $B$，得到 $\phi$。这是因为给定 $\omega=I\cup B$，每个 $I\subset\omega$ 在合并 $B$ 后的权都为
$$
                    Z_0^{-1}p^\omega\prod_{a\notin\omega}(1-p_a).
$$
偶子图数为 $2^{|\omega|-|V|+k(\omega)}$。若改为指定 $\partial I=S$，解数只可能保持或为零，故对任意非负测试 $H$ 都有
$$
   Z_0^{-1}\sum_{\partial I=S}p^I\,\mathbb E_B H(I\cup B)
                                                   \le \phi H .     \tag{3}
$$
这里不另给带源图作归一化，特别可令 $H=1$。

给定 $I$ 后，$B$ 的独立坐标方差分解给出 (2) 中不带 $l_a$ 的一份上界。具体地，若 $a\notin I$，该坐标的条件方差为 $p_a(1-p_a)$ 乘改动开闭后指示的差的绝对值。对 $B$ 平均，$1-p_a$ 正好由 $\nabla_a$ 在已开时为零计入。

还须估计 $F(I)=\mathbb E_B f(I\cup B)$ 的方差。取两份独立偶子图 $I,J$，对称差分解为欧拉分量，每个非空分量从其最小编号边的一个端点出发。分量的顺序、起点和欧拉回路都按对称差预先确定，允许回路经过同一点多次。沿顺序翻转各边，由 $I$ 到达 $J$。中间图允许有奇度点。比较两个端值时，因 $F\in[0,1]$，其差的平方至多是沿路每步差的绝对值之和。

在翻转 $a$ 的一步，让 $H$ 是两张相邻中间图中不含 $a$ 的一张，记 $K=H\triangle I\triangle J$。则
$$
    \partial H=\partial K=S,\qquad a\in K,\qquad p^I p^J=p^H p^K .
$$
$S$ 为空，或为本分量起点及 $a$ 的一个端点，所以至多有 $1+4l_a$ 种选择。给定 $H,K,a$ 和本步翻转方向可还原 $I,J$。事实上 $H\triangle K$ 确定整个行走顺序，$a$ 恰用一次。给定 $S$，有
$$
                 \sum_{K:\,\partial K=S,\ a\in K}p^K
                             \le p_a Z_0 ,
$$
删除 $a$ 后用 (3) 于新的奇度表即可。另一方面
$$
         |F(H\cup\{a\})-F(H)|\le\mathbb E_B|\nabla_a f(H\cup B)|.
$$
对 $H$ 再用 (3)，将这些上界相乘并按 $S$、两种方向、$a$ 求和就得到 (2)。按最小编号出发是为了避免把总点数乘在每个局部改动上。

## 依次揭示

按编号递增逐边揭示 $\omega$。给定过去后，将已开边收缩、已闭边删除，剩余仍是上述随机簇律，保留原编号。下一条边 $b$ 的两个结果条件概率都至少为 $c_\beta p_b$，由单边在给定所有其它边时的条件概率即得。

令 $u$ 为此时 $f=1$ 的条件概率，$u_z$ 为再给定下一结果 $z$ 后的概率。对 $x\log x$ 取零处值零。一步条件熵增量满足
$$
       \mathbb E_z[u_z\log(u_z/u)]
           \le \min\{u\log(1/(c_\beta p_b)),-u\log u\}
           \le C_\beta L_b u(1-u).
$$
首项利用 $u_z/u\le1/\Pr(z)$，末项在 $u\le1/2$ 和 $u>1/2$ 时各取一个界。对剩余图用 (2) 控制 $u(1-u)$。对过去平均后，剩余边 $a$ 的翻转差就是原事件在 $a$ 的翻转差。将所有步骤相加得
$$
    -\phi(f)\log\phi(f)\le
       C_\beta\sum_a p_a l_a\left(\sum_{l_b\le l_a}L_b\right)
                                          \phi|\nabla_a f| .         \tag{4}
$$

在应用时，先把 $P,M$ 两端再并作一个点用于计算 $k(\omega)$，判定事件 $f=\mathbf1_{P\not\leftrightarrow M}$ 时仍用原来的两个端点。此时 $\phi(f)=Z_-/Z_+$，$\phi(\cdot\mid f=1)=\mathbb P_-$，且 $|\nabla_a f|=f\mathbf1_{a\in C_\omega}$。由 (4) 得 (1)。

## 三维格的次数

固定 $N\ge2$、任意 Gibbs 态、任一轴 $e$。给定[盒外记录](contact.md#只给定外部记录)，再把盒内的全部垂直投影也给定，记为完整资料 $\mathcal R$。此时符号边强为 $t_{ij}=\beta |X_i X_j|$，$X_i=e\cdot s_i$，几乎处处严格正。给定资料的两份符号配分如上。取 $d(a)=2+\min_{i\in a}|i|_\infty$，按 $d(a)$ 在全格给边排号，收缩外簇时保留原标号，故 $l_a\le C d(a)^3$。

记 $C$ 为实际全格正负无穷簇接触边。有一致于盒 $D$ 的上界
$$
     \mathbb E_{\widehat\eta_e}
                      \log\frac{Z_+(\mathcal R)}{Z_-(\mathcal R)}
      \le C_{\beta,N}\left(1+
           \mathbb E_{\widehat\eta_e}\sum_{a\in C}
                   d(a)^6 \log d(a)\,\tanh t_a\right).              \tag{5}
$$
事实上 $L_b$ 的尾至多 $C e^{-c u}$，因为每个单点条件密度相对球面先验有固定上界，且 $\Pr(|X_i|<v)\le C v$。在 (1) 对每个 $a$ 将相应 $L_b$ 截到 $C_0\log d(a)$，截断以下得到 (5) 的主项。其余项先舍去接触指示及 $p_a$，用 $l_a^2\le C d(a)^6$ 和充分大的 $C_0$ 即可在全格求和。这里 $C_\omega$ 在保留的边上就是实际接触，因内部只接回有限多条边。

只给定盒外记录时记两份条件垂直投影律为 $\rho_-,\rho_+$，整份条件配分为 $\mathcal Z_-,\mathcal Z_+$。剩余差额恰是
$$
      \log\frac{\mathcal Z_+}{\mathcal Z_-}
           =D(\rho_-\Vert\rho_+)+
              \mathbb E_{\rho_-}\log\frac{Z_+(\mathcal R)}
                                         {Z_-(\mathcal R)} .
$$
因此 (5) 本身还没有把[可积接触积](contact.md#结论)换成仅需空间加权一阶矩的唯一性判据。
