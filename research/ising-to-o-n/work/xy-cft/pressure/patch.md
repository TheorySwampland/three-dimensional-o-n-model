# 稀疏保留中段真实角小盒

三维 $\beta_\chi$ 自由 XY，假设[非零全格距磁极限](../normalization.md)。按[严格端点](../endpoint/strict.md) $1<q=2\Delta<3/2$。标准固定端柱取任意无界曲率纪录 $T=\mathcal T_R\to\infty$。令 $D$ 为中段，距两端至少 $cR$，$M=|D|\asymp R^3$，$a=a_R$，$B=M a^2$。以下为研究推导，待复核。

## 真值试验

对每个 $i\in D$ 独立地以概率 $p=t/B$ 保留其周围半径 $r$ 的格立方盒 $B_i$，截于柱内。给出被保留的位置和所有这些盒子中的**每个真实角度**，记为 $\mathcal R$。两端共同转角 $\alpha$ 时记真实律为 $P_\alpha$。令 $F,G$ 为[固定端角得分](angle.md)。则有固定 $\gamma,c_0,\eta>0$，使
$$
    1\le t\le T^\gamma,\qquad r\le c_0\sqrt{\log T}
       \quad\Longrightarrow\quad
   \boxed{\qquad
       \mathbb E|\mathbb E[F+G\mid\mathcal R]|^2
           \le C T^{1-\eta},\qquad
       \|P_\alpha^\mathcal R-P_0^\mathcal R\|_{\rm TV}
           \le C|\alpha| T^{(1-\eta)/2}.
   \qquad}                                                          \tag{1}
$$
特别在 $t=T^\gamma$，读到的真实盒数以高概率为 $T^\gamma/a_R^2$ 的常数倍。也可从 $D$ 中不放回等概率选取 $\lfloor T^\gamma/(2a_R^2)\rfloor$ 个中心。无需额外给各个角加噪声，也不需增长纪录的同步选择。

## 局部重抽与增强

先抽一份真实原图 $s$。给定它后，对所有 $i\in D$ 独立抽取 $B_i$ 内的角表 $Z_i$，用原图上给定该盒外角的 Gibbs 条件律。即使盒子相交，仍按此法生成不同的字母。每个字母的参考概率是盒内的零场自由边界 Gibbs 律。以 $D_i$ 表整个字母的共同转角导数。

记字母条件密度为 $k_i(z;s)$，它只读 $B_i$ 的紧邻外点。写 $C_r=\exp(C(1+r)^2)$，允许增大绝对常数 $C$。由穿盒边数及二次微分，
$$
       C_r^{-1}\le k_i\le C_r,\qquad
       |D_i^2 k_i|\le C(1+r)^4 k_i .
$$
取 $\tau=c_1(1+r)^{-4}$，$c_1$ 充分小。按[增强一字母](bernoulli.md#加强一个字母)，用 $k_i^\sharp=k_i-\tau D_i^2 k_i$ 逐个独立生成加强字母。所有强弱条件密度仍在 $[C_r^{-1},C_r]$。

单字母的真实边缘 $f_i=\mathbb E k_i$ 就是原图角表在该盒的密度。对任意固定 $z$，
$$
              |D_i f_i(z)|\le C_r a T^{(1-\delta)/2} .               \tag{2}
$$
确实固定盒外资料时，重抽不依赖端角。共同旋转端点给 $Z_i$ 的边缘刚性转动。故左端是有界函数 $s\mapsto k_i(z;s)$ 与 $F+G$ 的配对绝对值。由[单枚外端的后果](transverse.md#单枚外端的后果)可用 $C_r (K_h h)_i=C_r m_i$ 控制，再用[一臂增益](../charge/soft.md)。这里 $k_i$ 的支撑只需增至半径 $r+1$。

## 总关联熵

记 $\mu_i^\sharp$ 为加强字母的真实边缘，
$$
      a_{i,z}(s)=
          \frac{k_i^\sharp(z;s)}{\mathbb E k_i^\sharp(z;s)}-1,\qquad
      L_i(s,s')=\int a_{i,z}(s)a_{i,z}(s')\,d\mu_i^\sharp(z).
$$
这里 $s,s'$ 为独立原图，$a_{i,z}$ 中心化且模至多 $C_r$。对所有 $0\le v\le1$ 有
$$
  D^\sharp(v)=
      \mathbb E_{v,S}D\left(P_{Z_S^\sharp}\ \Big\Vert\
                           \bigotimes_{i\in S}\mu_i^\sharp\right)
         \le C_r(vB)^2(1+vB)^{C_2} .                              \tag{3}
$$
$\mathbb E_{v,S}$ 指独立保留率 $v$ 的掩膜期望。事实上按密度二阶矩上界、Jensen 和独立性，
$$
       D^\sharp(v)
           \le \log\mathbb E\prod_{i\in D}(1+vL_i(s,s'))
           \le \log\mathbb E\exp\left(v\sum_{i\in D}L_i(s,s')\right).
$$
各个 $1+L_i$ 非负，因它是两个正密度的内积。最后一项正是[局部表重叠 (4)](white.md#平滑确定读数的-fisher-界)的形式。那里对有限指标 $j$ 求和，这里改成对 $z$ 取概率积分。证明中中心化以前的模平方积分至多 $C_r$，不要求角导数界。具体可按同样的 Jensen 先把中心化换成减独立副本，分色后逐次展开，逐项积分用 [横向全矩 (1)](transverse.md)，再对两份独立零场的重叠应用该文所引[增压 (5)](white.md#平滑确定读数的-fisher-界)。各项均绝对可积。由此得 (3)。

## 回到真实小盒

由[共同运动 Fisher (3)](bernoulli.md#加强一个字母)及 (2)–(3)，读出所选全部重抽字母的真实旋转信息至多
$$
                  C_r\big[t T^{1-\delta}+t^2(1+t)^{C_2}\big].
$$
若所选盒子彼此无交且没有格边相连，则给定这些盒子并集以外的资料，内部本来就条件独立。故此时在任何端角下，重抽读数的联合律与真实角读数的联合律相同。其余掩膜出现的概率至多
$$
                  C(1+r)^3 M p^2
                   = C(1+r)^3 t^2 R^{2q-3+o(1)} .
$$
每个这种掩膜的真实角信息至多为 $C T$，因为全部盒子都在一个固定比例的中段内，应用[两侧真实角信息](visible.md#单侧真记录的角信息)即可。于是总 Fisher 除以 $T$ 的上界为
$$
     C_r\left[t T^{-\delta}+\frac{t^2(1+t)^{C_2}}T\right]
                        +C(1+r)^3 t^2 R^{2q-3+o(1)} .
$$
用 $2q<3$ 及 $T\le C R$，先选 $\gamma$ 再选 $c_0$ 充分小，右边为 $T$ 的负幂。Fisher 恰为 (1) 第一项，沿共同角积分给第二项。不放回固定个数版本由给定数量后均匀选点及信息随数量不减得到，所选数达到目标的概率趋于一。

## 两端小角

令 $\alpha=T^{-1/2+\epsilon}$，$0<\epsilon<\eta/2$。与[两枚端点角](../charge/report.md)一样，两端各取 $\pm\alpha$，符号 $A,B$ 与柱内自旋共同归一。条件于两号相同，(1) 说明小盒报告在两个可能号下的总变差趋零。不同号的先验概率至多 $\exp(-c T^{2\epsilon})$。因此
$$
    \mathbb E\left\|
       P(A,B\mid\mathcal R)-\tfrac12(\delta_{++}+\delta_{--})
                \right\|_{\rm TV}\to0.
$$
若反过来能用这些原始小盒断开两端所携带的角信息，就排除无界曲率。目前尚未证明这一点。
