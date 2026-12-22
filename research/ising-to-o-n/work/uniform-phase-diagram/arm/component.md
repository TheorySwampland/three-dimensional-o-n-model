# 在条件磁化的连通分量上平均横向符号

三维最近邻单位球面铁磁，$3\le N<\infty$，$\beta$ 在 $(0,\infty)$ 的紧区间上。取齐次场 $hX,\ 0<h\le1$，取任意一个横向单位坐标 $Y$。先在边长 $L$ 的偶周期立方体上工作，记 $\mu$ 为其 Gibbs 律，$V=L^3$。以下为研究证明，待复核。

**结论。** 对一切确定的 $|f_i|\le1$（可随体积改变），
$$
  \boxed{\qquad
       \limsup_{L\to\infty}\frac hV
           \operatorname{Var}_{\mu}\left(\sum_i f_iY_i^2\right)
                        \le C h^\gamma,\qquad
                \gamma=\frac1{81011}.
     \qquad}                                                         \tag{1}
$$
无需零场磁化下界。这里估计的是一个横向分量的平方，允许各横向平方共同涨落。只用[无迹二次型的估计 (3)](../../phase-diagram/wick.md)还会漏掉这部分。下面把[隐去一平面的方差证明](../../center-kernel/projection.md)中的边项与[横向一臂 (1)](transverse.md)配合。块的位置由振幅决定，形状不作要求。

## 一　两根隐轴

在 $X,Y$ 外再取一根坐标 $Z$。隐去 $X,Z$，以 $z$ 记余下的 $N-2$ 维投影，含 $Y$。给定 $z$ 的平面半径为 $r_i=\sqrt{1-|z_i|^2}$，角系统是耦合 $\beta r_i r_j$、场 $h r_i$ 的圆周模型。记
$$
          m_i=\mu(X_i\mid z),\qquad
          M_{ij}=\mu(X_iX_j-Z_iZ_j\mid z).
$$
它们都只依赖半径表。由[同号荷的矩阵界 (1)](../../longitudinal-zero/balance.md#实场与记录)，
$$
               m_i\ge0,\qquad M_{ij}\ge0,\qquad
                          mm^{\mathsf T}-M\succeq0 .
$$
又有 $M_{ii}\ge m_i^4$，因为[圆周整数荷 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)给出条件二次谐波至少为一次谐波的四次方，且 $r_i^2\ge r_i^4$。由二阶主子式，
$$
 \begin{aligned}
 M_{ij}
   &\ge m_i m_j-\sqrt{(m_i^2-M_{ii})(m_j^2-M_{jj})}\\
   &\ge m_i m_j(1-\sqrt{1-m_i^2})
    \ge \tfrac12 m_i^3 m_j .                                        \tag{2}
 \end{aligned}
$$
这是使用整张条件平面而非只用一根隐轴的地方。

对光滑 $\psi(z)$ 记 $w_i=\partial_i\psi$，$w_i^Y$ 为 $Y$ 分量，取 $F=\sum_i f_iY_i^2$。用[分部、平方恒等式及像的稠密性](../../center-kernel/projection.md)，有
$$
 \begin{aligned}
    \mu(F\mathcal L\psi)
           &=2\mu\sum_i f_i m_i Y_i w_i^Y,\\
    \|\mathcal L\psi\|_2^2
           &\ge \mu\left[h\sum_i m_i |w_i|^2+
                  \beta\sum_{\langle i,j\rangle}
                              M_{ij}|w_i-w_j|^2\right] .
 \end{aligned}                                                       \tag{3}
$$
$\mathcal L$ 的像稠密于投影边缘的零均值空间。下面只估计右侧内积，不对随机选出的块作微分。

## 二　小分量的总影响

给定 $0<\tau<1$，把 $m_i\ge\tau$ 的点取诱导子图。对任一连通分量 $D$，有
$$
         \max_{i\in D}m_i\le (h+6\beta\tau)|D| .                     \tag{4}
$$
事实上给定 $z$ 后只转动 $D$ 内的 $XZ$ 平面，对 $Z_i$ 作分部积分。用 $\langle\cdot\rangle$ 表示该条件律，
$$
 m_i=h\sum_{j\in D}\langle Z_i Z_j\rangle+
     \beta\sum_{\substack{j\in D,\ k\notin D\\j\sim k}}
         \left(\langle Z_i Z_j X_k\rangle-\langle Z_i X_j Z_k\rangle\right).
$$
两个三点均非负，且第一个至多为 $m_k$。确实再给定全部绝对值，$X$ 符号为非负场 Ising，$Z$ 符号为独立的零场 Ising，后者的二点在 $[0,1]$ 内。每个外邻的 $m_k<\tau$，这给出 (4)。

取整数 $n\ge1$，舍去未达阈值的点及 $|D|<n$ 的分量。在 (3) 第一行只保留这些舍去点时，绝对值由质量项及 Cauchy 控制为
$$
        C\sqrt{(V/h)n(h+\tau)}\,\|\mathcal L\psi\|_2 .               \tag{5}
$$
其余每个分量都可按固定顺序分成连通块 $B$，满足 $n\le |B|\le 7n$。取一棵有根生成树，自最深处起在子树累计至少 $n$ 时切下该子树。所切部分至多有六支各小于 $n$ 的子树及一个根。若最后剩下不足 $n$ 的连通部分，合入与它相邻的一块即可。

## 三　连通块内的起伏及常数

记 $m(B)=\sum_{i\in B}m_i,\ w_B=m(B)^{-1}\sum_B m_i w_i$。先在 (3) 第一行用 $w_i-w_B$。每个块内路径长至多 $7n$，故由 (2)
$$
     \sum_{i\in B}|w_i-w_B|^2
       \le C n^2\tau^{-4}\!
                     \sum_{\langle i,j\rangle\subset B}
                                    M_{ij}|w_i-w_j|^2 .
$$
对块求和再用 (3)，内积的这部分至多为
$C\sqrt V n\tau^{-2}\|\mathcal L\psi\|_2$。

保留下来的 $w_B$ 项至多为
$$
  2\left(\frac1h\,\mu\sum_B
           \frac{(\sum_{i\in B}f_i m_iY_i)^2}{m(B)}\right)^{1/2}
                                           \|\mathcal L\psi\|_2 .     \tag{6}
$$
再给定所有 $Y$ 的垂直投影。整个划分、$m_i$ 和 $m(B)$ 都不读任何 $Y$ 符号。该符号系统是零场铁磁，其二点等于给定振幅下的 Wolff 簇连接概率。取整数 $1\le R<L/4$，记 $q_i$ 为给定这些资料后 $i$ 连到其半径 $R$ 的盒面的概率。对同块两点，距离至少 $R$ 时 $Y_iY_j$ 的条件均值在 $[0,q_i]$ 内，其余用上界一。故
$$
 \begin{aligned}
   \mu\sum_B\frac{(\sum_B f_i m_iY_i)^2}{m(B)}
   &\le\mu\sum_B\frac1{m(B)}\sum_{i\in B}m_i(C R^3+q_i m(B))\\
   &\le C V R^3/n +\sum_i\mu q_i .
 \end{aligned}                                                       \tag{7}
$$
第一项只付每块一次，因块数至多 $V/n$。尤其无需 $n\tau$ 很大。最后一项已去掉选块条件，每点在热力学极限至多为 $C R^{-1/4500}$，见[全温区横向一臂](transverse.md#结论)。这里一臂只读固定有限盒，故先在每个固定的 $h,R$ 传递极限。

由 (3)、(5)–(7) 及像的稠密性，得到
$$
     \limsup_{L\to\infty}\frac hV\operatorname{Var}_\mu F
       \le C\left[n(h+\tau)+h n^2\tau^{-4}+R^3/n+ R^{-1/4500}\right].
                                                                       \tag{8}
$$
取 $R=\lceil h^{-4500\gamma}\rceil,\ n=\lceil h^{-13501\gamma}\rceil,\ \tau=h^{13502\gamma}$，四项皆为 $O(h^\gamma)$。$h=1$ 可直接用质量项，故 (1) 成立。

## 四　任意偶投影读数

对相同的 $z$，令 $D$ 含 $k\ge1$ 个位置，$G((z_u)_{u\in D})$ 在全部 $z$ 同时反号下不变，每个单点欧氏梯度的模至多为一。取光滑函数，位置可随体积改变，$k$ 固定。则
$$
       \limsup_{L\to\infty}\frac hV
          \operatorname{Var}_\mu\sum_x f_x G((z_{x+u})_{u\in D})
                     \le C_N k^4 h^\gamma .                         \tag{9}
$$
常数还可依赖逆温度紧区间。特别地 $Y_iY_{i+d}$ 的平移和有 (1) 的界，常数与位移 $d$ 无关。

在 (3) 首行对 $G$ 的 $k$ 个槽分别计费。固定一个槽 $u$，在点 $i$ 出现的向量是支在 $i+D-u$ 上、模至多一的梯度读数乘 $f_{i-u}$，仍乘 $m_i$。小分量和块内差原样估计。对块常数项，在每根可见轴上给定振幅并抽符号开边，另给定隐藏分量，各可见轴条件独立，开簇符号独立公平。若 $i+D-u$ 与 $j+D-u$ 之间在所有可见轴上均无开簇相通，就可反转所有触及第一组的可见簇，梯度内积变号。因而内积的条件均值绝对值受相通概率控制。每个 $i$ 至多 $C k^2 R^3$ 个 $j$ 使两组相距不足 $R$，其余只计第一组 $k$ 点在各可见轴上的一臂概率之和。式 (7) 右侧除以 $V$ 后在极限中改为
$$
                  C_N(k^2 R^3/n+k R^{-1/4500}) .
$$
这里两次给定资料可合并为给定可见绝对值及隐藏坐标，随机块、权都不变。对每槽取平方根后相加再平方，便得 (9)。若 $G$ 只假定各点 Lipschitz，可先逐点投影回闭球延拓，在欧氏空间磨光并保留同时反号对称，再于各有限图取极限。
