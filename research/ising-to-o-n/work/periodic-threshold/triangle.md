# 两个横向标号与第三个观测窗

在[两窗分解](factor.md)的有限易面模型中，保留 $s_i=(u_i,Z_i,U_i)$ 和 $K_{ij}=\langle Z_i Z_j\rangle$ 的记号，$N\ge3$。两条未受场轴具有同时 $O(2)$ 对称性。另外取有 $n\ge1$ 个标号的列表 $B$，写
$$
 \Delta_i=\sum_{r\in B}K_{i r},\qquad \Delta_j=\sum_{r\in B}K_{j r}.
$$
这里及下文每个标号都代表对应的格点，标号之间可以重合，亦允许与 $i,j$ 重合。

## 结论

在活动子空间内的任一单位方向 $d$ 上，
$$
 \boxed{\quad |\operatorname{Cov}(Z_iZ_j,d\cdot u_k)|^2
           \le 2 K_{ij}K_{ik}K_{jk} .\quad}                           \tag{1}
$$
若 $G=\prod_{r\in B}(v_r\cdot s_r)$，各 $v_r$ 为任意与 $Z$ 轴垂直的单位向量，可以用到 $U$，则绝对常数 $C$ 给
$$
 \boxed{\quad
        |\operatorname{Cov}(Z_iZ_j,G)|
                \le C^n\sqrt{K_{ij}\Delta_i\Delta_j} .
 \quad}                                                              \tag{2}
$$
同轴实场普通各向同性图上 $N\ge4$ 的 (1) 已有[多留一根轴的短证明](../os/vector/escape.md#逐点的响应界)，也见[轴向三点核](../embedding/association/response.md)。这里允许活动空间用满 $N-2$ 个分量、易面耦合和对数凹活动权。三分量且场扩至平面时另有[实稳定证明](../dimer-hit/cubic/planar-qubit.md)给出 (1) 右边系数四。

对普通各向同性图，$J_{kl}>0$ 的一条边满足
$$
 \boxed{\quad
 |\partial_{J_{kl}}K_{ij}|\le
   C_N(1+J_{kl}^{-1/2})
       \sqrt{K_{ij}(K_{ik}+K_{il})(K_{jk}+K_{jl})} .
 \quad}                                                              \tag{3}
$$
因此可对 $\sqrt{K_{ij}}$ 积分，单条边减至零的系数可积。此处仍可有任意活动场和对数凹活动权。

## 一　三标号

先取三分量易面图，允许[三分量定理](../ising-ii/lorentz.md#三分量易面定理)的截断单点权。写 $T$ 为活动轴。在[两窗分解的三分量核](factor.md#三分量易面核)中取
$$
 D(s)=\tfrac12(I+T\sigma^3+Z\sigma^1+U\sigma^2),\qquad
 P(x,y)=\sum_{\alpha,\gamma}
 \left\langle\bigotimes_r D(s_r)\right\rangle_{\alpha\gamma}
   x^\alpha y^{\mathbf1-\gamma}.
$$
此核齐次、多重仿射、非负且为 Lorentzian。每个标号的对角矩阵元 $0,0$ 和 $1,1$ 分别对应单项式 $y,x$，两个翻转分别对应 $xy$ 和 $1$。

取 $i,j,k$ 三个标号。记
$$
 p_{ab}^c=R_{abc,abc},\qquad e^c=R_{10c,01c},\qquad
 p^c=\sum_{a,b}p_{ab}^c,\qquad R=\langle D_i\otimes D_j\otimes D_k\rangle .
$$
对另外两对的翻转类似记 $e_{ik}^b,e_{jk}^a$，上标总指剩下那一位的对角值。矩阵实对称，翻转方向对换不改变数值。于是
$$
 e^0+e^1=K_{ij}/2,\quad \sum_b e_{ik}^b=K_{ik}/2,\quad
 \sum_a e_{jk}^a=K_{jk}/2 .
$$

固定 $a,b$。对 $i$ 位表示对角值 $a$ 的那个变量求偏导，将所得二次式只保留 $i$ 位另一变量、$j$ 位对角值 $b$ 的变量及 $k$ 位两个变量。按[四变量行列式](../ising-ii/lorentz.md#齐次核和二次判据)，
$$
 \left|\sqrt{e^0 p_{ab}^1}-\sqrt{e^1 p_{ab}^0}\right|
                         \le\sqrt{e_{ik}^b e_{jk}^a}.
$$
事实上四个变量两两组合，四个跨项系数为 $e^0,e^1,p_{ab}^0,p_{ab}^1$。余下两项中一个在 $i$ 位有两个变量、在 $k$ 位没有变量，另一个在 $k$ 位有两个变量、在 $j$ 位没有变量，正给右边的两个系数。对 $a,b$ 用平方和及欧氏范数的反三角不等式，
$$
 \left|\sqrt{e^0 p^1}-\sqrt{e^1 p^0}\right|\le\tfrac12\sqrt{K_{ik}K_{jk}}.
$$
两根式之和至多 $\sqrt{K_{ij}/2}$。而 $\operatorname{Cov}(Z_iZ_j,T_k)=4(e^0p^1-e^1p^0)$，这就给出 (1)。

## 二　任意多标号的第三窗

仍在三分量图上，第一窗取 $i,j$，第二窗取 $B$，把后者的 $2n$ 个变量合记为 $v$。第一窗四个变量按两组记为 $x_i,y_i$ 和 $x_j,y_j$。按第一窗的单项式取 $P$ 的系数，剩余多项式的变量为 $v$。写
$$
 F=[x_i y_i]P,\qquad
 D_{pq}=[pq]P\quad (p\in\{x_i,y_i\},\ q\in\{x_j,y_j\}),\qquad
 T_*=\sum_{p,q}D_{pq}.
$$
取系数时所有未指明的第一窗变量次数为零。$T_*$ 是在 $i,j$ 两位作部分迹的核，$F$ 为这两位相反翻转的一个方向。对 $v\in[1/2,1]^{2n}$，非负性、总迹为一及矩阵范数不超过一给出
$$
             2^{-n}\le T_*(v),\qquad F(v)+T_*(v)\le 2^{n+2}.
$$
令 $\delta=\sqrt{\Delta_i\Delta_j}$。

### 相反翻转

对不同的两个 $v$ 变量 $v_r,v_s$，有
$$
 |(\partial_r F)(\partial_s D_{pq})-(\partial_s F)(\partial_r D_{pq})|
                           \le C^n\sqrt{F(v)}\,\delta .             \tag{4}
$$
这里用变量的一组新自变量作微分，把 $v$ 固定为方向。先对 $p$ 求偏导，再沿 $v$ 作 $n-1$ 次方向导数并除以 $(n-1)!$。保留的四个变量为 $i$ 位除 $p$ 外的另一变量、$q$ 以及第 $r,s$ 个第二窗变量。所得二次 Lorentzian 式的四个跨项系数就是 (4) 的四个偏导。第一组纯项要求 $i$ 翻转而 $j$ 对角，第二组纯项要求 $j$ 翻转而 $i$ 对角。各自系数至多 $C^n\Delta_i$ 和 $C^n\Delta_j$。确实，固定一组翻转位置后，非负矩阵元的和为相应的 $Z$ 坐标积均值。给定除 $Z$ 以外的投影，$Z$ 符号的零场 FK 簇若含单独一个第一窗翻转，就必须再含第二窗翻转。对其配对标号作并集界即可。对翻转集合求和至多付 $2^n$，且 $v$ 的分量至多一。

由四变量行列式，两根号乘积之差绝对值至多 $C^n\delta$。根号乘积之和至多 $C^n\sqrt{F(v)}$，因为 $\partial_r F,\partial_s F\le2F(v)$ 且对 $D_{pq}$ 亦然。相乘即得 (4)。

对 $p,q$ 求和，再乘 $v_s$ 对 $s$ 求和。两多项式都是 $n$ 次齐次，故
$$
  n|(\partial_r F)T_*-F\partial_r T_*|\le C^n\sqrt{F(v)}\,\delta .
$$
若 $F$ 非零，多项式在当前立方体处处为正。用 $T_*$ 的下界得到
$$
                  |\partial_r\sqrt{F/T_*}|\le C^n\delta .
$$
若 $F$ 恒零则直接成立。记 $b=\sqrt{F(\mathbf1)/T_*(\mathbf1)}$，积分后有
$$
        |F(v)-b^2T_*(v)|\le C^n(b\delta+\delta^2).
$$
逐变量用 $1/2,1$ 插值，每个系数仍满足该界，只需改变 $C$。对第二窗取迹，得
$$
         |K_{ij}/2-b^2|\le C^n(b\delta+\delta^2),\qquad
         b\le \sqrt{K_{ij}}+C^n\delta .
$$
最后逐系数有
$$
 \left|[v^\alpha](F-\tfrac12 K_{ij}T_*)\right|
              \le C^n(\sqrt{K_{ij}}\,\delta+\delta^2).              \tag{5}
$$
同理适用于 $[x_j y_j]P$。

### 同向翻转

两位都取 $xy$ 时，记 $F_2=[x_i y_i x_j y_j]P$。$n<2$ 时它为零。$n\ge2$ 时，在 $\mathbf1$ 处选一对 $p,q$ 使 $D_{pq}(\mathbf1)\ge1/4$。对 $p,q$ 各求一次偏导，再沿第二窗的全一向量作 $n-2$ 次方向导数，除以 $(n-2)!$。把第二窗变量全部代为 $t$，第一窗余下两个变量记为 $x,y$。得到 Lorentzian 二次式
$$
            c t^2+d tx+e ty+f xy .
$$
这里 $c=\binom n2 D_{pq}(\mathbf1)$，$f=F_2(\mathbf1)$。如 (4) 中单独一个第一窗翻转的估计，$d\le C^n\Delta_i$，$e\le C^n\Delta_j$。Hessian 至多有一个正特征值，其三阶行列式 $2f(de-cf)$ 非负，故 $f\le C^n\delta^2$。由系数非负性，这个上界适用于每个系数。两位都没有变量时，矩阵转置将其化为两位都有 $xy$，第二窗对应矩阵元亦作转置，故同界成立。

### 取迹

$Z_i Z_j$ 的 Pauli 插入给出两位都翻转的四项之和。相反翻转的两项由 (5) 给出主项 $K_{ij}T_*$，同向翻转只给误差。对第二窗取任意单位方向读数的 Pauli 张量积迹，每个所乘系数模至多一。故三分量图上有
$$
              |\operatorname{Cov}(Z_iZ_j,G)|
       \le C^n(\sqrt{K_{ij}}\delta+\delta^2).                        \tag{6}
$$
此式还允许 $G$ 的方向用到 $Z$。当 $G$ 不用 $Z$ 时，给定除 $Z$ 外的投影，$Z_iZ_j$ 条件均值非负，故左边还至多为 $2K_{ij}$。对 $\delta\le\sqrt{K_{ij}}$ 用 (6)，对 $\delta>\sqrt{K_{ij}}$ 用此平凡上界，恰得 (2)。

## 三　保持一个横向二点作弦定位

对 $N\ge4$，要传递的 (1)、(2) 都形如
$$
             \operatorname{Cov}(Z_i Z_j,G)\le A\sqrt{K_{ij}\Delta_i\Delta_j},
                                                                         \tag{7}
$$
其中 $|G|\le1$，另一符号由 $G$ 反号给出。这里 (1) 用 $A=\sqrt2$。若有严格反例，可用
$\sqrt{xy}=\inf_{t>0}(t x+t^{-1}y)/2$
选固定 $t>0$，使把最后两个因子的几何平均放大为算术平均后仍为反例。置
$$
        F=Z_i Z_j,\qquad
        L=\tfrac A2\sum_{r\in B}(t Z_i Z_r+t^{-1}Z_j Z_r).
$$
当前律有 $\operatorname{Cov}(F,G)>\sqrt{\mathbb E F}\,\mathbb E L$，且 $m=\mathbb E F>0$。在所有逐点定位得到的律下，给定除 $Z$ 外的投影后符号 Ising 不变，故 $m\ge0$，$\mathbb E L\ge0$。$m=0$ 时因 $G$ 不用 $Z$ 而不能严格违反。

按[逐点弦定位](../ising-ii/lorentz.md#任意分量数的协方差支配)，每一步取当前 $m$，把下列两个函数乘上未归一化权并作定位，
$$
                  (F-m)G-\sqrt m\,L\ \pm D(F-m),
       \qquad D>1+\|L\|_\infty/\sqrt m .
$$
若新律的 $\mathbb E'F=m'$，则 $|\sqrt{m'}-\sqrt m|\le|m'-m|/\sqrt m$。两积分仍严格正，故把第一项的 $m$ 换成 $m'$、第二项的 $\sqrt m$ 换成 $\sqrt{m'}$ 后仍有严格正性。每步重新取 $D$ 即可。这里选择固定横向对的均值作中心，避免要求三个变量乘积的平方根是凹函数。

定位后 $Z_l=R_l V_l,\ U_l=R_l W_l$，$u_l=p_l+R_l q_l T_l$，其中 $0<R_l\le1$。单个活动读数扣掉常数后为 $R_k$ 乘一个系数绝对值至多一的 $T_k$。因此 (1) 右边和左边有共同的 $R_i R_j R_k$，三分量结论排除严格反例。对 (2)，把 $G$ 按常数项和带 $R_r$ 的线性项展开，取线性项的非空标号集记为 $S$。对应协方差的上界至多
$$
 R_i R_j C^{|S|}\sqrt{\widetilde K_{ij}}\,
   \left(\prod_{r\in S}R_r\right)
        \sqrt{\left(\sum_{r\in S}\widetilde K_{ir}\right)
              \left(\sum_{r\in S}\widetilde K_{jr}\right)},
$$
$\widetilde K$ 为三分量核。将乘积各放一份入根号中的两个和，每份乘积对各个 $r\in S$ 至多 $R_r$，故该式至多 $C^{|S|}\sqrt{K_{ij}\Delta_i\Delta_j}$。对所有子集求和只须把预先选用的常数放大为 $1+C$。这样排除了反例，证得 (1)、(2)。

## 四　边响应

取 $B=\{k,l\}$。在普通各向同性图上，将 $s_k\cdot s_l$ 拆成活动轴、$U$ 轴和 $Z$ 轴。除最后一项外，(2) 均可用。由横向旋转，
$$
 \operatorname{Cov}(Z_iZ_j,Z_kZ_l)
 =\operatorname{Cov}(Z_iZ_j,U_kU_l)
     +\langle Z_iZ_k U_jU_l\rangle+\langle Z_iZ_l U_jU_k\rangle .
$$
后两项非负，给定活动坐标后直接展开零场圆周耦合可知。其和为
$\tfrac14\langle z_i z_j\bar z_k\bar z_l\rangle$，$z=Z+\mathrm i U$。用[配对上界 (2)](../phase-diagram/slot.md#二切平面与重复度)得其至多 $2(K_{ik}K_{jl}+K_{il}K_{jk})$。故包括 $J_{kl}=0$ 的情形有
$$
 |\partial_{J_{kl}}K_{ij}|
     \le C_N\sqrt{K_{ij}\Delta_i\Delta_j}
                   +2(K_{ik}K_{jl}+K_{il}K_{jk}).                    \tag{8}
$$

若 $J_{kl}>0$，对 $Z_kZ_l$ 项还可作另一估计。条件于除 $Z$ 以外的全部投影，置 $a_x=|Z_x|$，则 $Z$ 符号的条件模型为零场 Ising，边耦合 $J_{kl}a_k a_l$。在删去该边后的条件律中用下标 $-$ 记符号矩 $C_-$，$b=\tanh(J_{kl}a_k a_l)$。恢复此边后，符号二点与四点分别为
$$
 \frac{C_-(ij)+b C_-(ijkl)}{1+b C_-(kl)},\qquad
 \frac{C_-(ijkl)+b C_-(ij)}{1+b C_-(kl)} .
$$
重复标号按符号平方为一消去。因各项非负，第二式至多为第一式除以 $b$。乘回振幅，用 $a_k a_l/b\le 1+1/J_{kl}$，零振幅处按连续性解释。故
$$
      0\le\langle Z_iZ_jZ_kZ_l\rangle\le (1+1/J_{kl})K_{ij}.
$$
其余各项都不用 $Z$，所以整个导数绝对值至多 $C_N(1+J_{kl}^{-1})K_{ij}$。把这一上界与 (8) 取小，二次项用几何平均，得 (3)。

沿有限图上的非负边曲线以及活动实场曲线，(1)、(3) 因此给
$$
 \left|\frac d{dt}\sqrt{K_{ij}}\right|
 \le \frac1{\sqrt2}\sum_k|\dot H_k|\sqrt{K_{ik}K_{jk}}
    + C_N\sum_{k<l} (1+J_{kl}^{-1/2})|\dot J_{kl}|
                        \sqrt{(K_{ik}+K_{il})(K_{jk}+K_{jl})}.
$$
先在正耦合且 $K_{ij}>0$ 时微分。积分版本可先将根号内的 $K_{ij}$ 加正小量，允许变动边降到零时可按 $\sqrt{J_{kl}}$ 作分段光滑插值并取端点极限。此处尚未把曲线中间的核换成两张端点图的核。
