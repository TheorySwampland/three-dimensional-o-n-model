# 单窗方差上界给任意有旋窗的四阶严格性

**条件定理，研究推导待复核。** 三维自由 XY，$0<\beta_a\le\beta_\chi$，$a\downarrow0$。设有[非零分离磁二点](phase.md)，容许磁二点有接触。记 $X_a$ 为按逐键线积分取的真空净流。对实光滑紧支向量测试 $f$，$\operatorname{curl}f\ne0$，有
$$
           \boxed{\qquad
             \sup_a\mathbb E X_a(f)^2<\infty
                  \ \Longrightarrow\
             \liminf_{a\to0}\operatorname{cum}_4 X_a(f)>0 .
                         \qquad}                                     \tag{1}
$$
方差上界可以换成**另一枚**固定非梯度窗的方差上界。还可只给轴向某一方向的分离流上盖
$$
       \limsup_{a\to0}a^{-4}\langle j_1(0)j_1(\lfloor t/a\rfloor e_0)\rangle
                           <\infty\quad(t>0) ,                        \tag{2}
$$
这里 $j_1$ 为第 $1$ 方向的实角流，$e_0$ 为第 $0$ 方向的单位向量。若每一磁聚点的 $rG(r)$ 在原点无界，则[长波下界](lower.md)已经去掉了 (2)。本页允许 $rG(r)$ 有限，包括无质量自由磁协方差。不要求流极限的旋转或四阶上界。

## 转成四端不等式

给定任一非梯度方差窗，即有[逐温度估计](../match/pair.md#一个窗读出尺度)，故有 (2)。只给 (2) 时，沿别的轴同样成立。必要时使用[法切向比较](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)及轴向单调。下文只用以下结论。对每个固定紧集内的实向量测试 $U$，与某一坐标反射面有固定正距 $\eta$，完全在反射面的一侧，角流窗
$$
               J_a(U)=\sum_e j_e A_e(U)
$$
的反射范数至多 $C_\eta\|U\|_\infty$。确实每一键的反射范数至多 $C_\eta a^2$，线积分至多 $a\|U\|_\infty$，取三角不等式即可。

先取纯磁分离核极限，记点积二点为 $G(r)$。选 $c$ 及 $i,j$ 使 $\partial_i f_j(c)-\partial_j f_i(c)\ne0$。取 $D$ 充分大，$r$ 充分小。用独立均匀球方向 $n,m\in\mathbb S^2$，置
$$
           p=r n,\quad q=Dr m,\qquad
           (x_0,y_0,z_0,w_0)=(c,c+p,c+p+q,c+q).
$$
同[平行四边形四球](lower.md#平行四边形的四个小球)，取格点最近的 $c,p,q$，四点再各加一枚独立同律的小位移，半径 $\epsilon r$。$0<\epsilon<1/10$。算 $\mathfrak d$ 时用 $Y=X_a(f)$。四个球都互离，包括 $n,m$ 共线的情形。近边两对距离至多 $(1+2\epsilon)r+O(a)$，其它跨边距离至少 $(D-1-2\epsilon)r-O(a)$。由 $G(Dt)\le G(t)/D$，选取统一的 $D$ 即有[四球的磁因子比较](lower.md#荷表-gram-的空间求和)。

假如沿一列 $\operatorname{cum}_4Y\to0$，则在此列有
$$
                    \mathbf E\, n_i m_j \mathfrak d\longrightarrow0
                           \qquad(r,\epsilon\text{ 固定}) .             \tag{3}
$$
确实对每一对方向，用[漂移不等式 (4)–(5)](lower.md#一次多项式给出的漂移比较)及该文的双荷向量 $Z_c$，位置平均的 $\mathbf E|\mathfrak d|^2$ 至多 $C_{r,\epsilon}\sqrt{\operatorname{cum}_4 Y}$，常数与方向无关。这里只需同一中心的两份点表。亦可从[四端可加性 (4)](rank.md#四端漂移的缺陷)直接得到 (3)，这留待下面的相位应用。

## 小球内只用端口

由[平移差恒等式 (7)](lower.md#平行四边形的四个小球)，平均 (3) 可换成
$$
   \mathbf E\, n_i m_j\left[
       - b_{x-y}(f(\cdot+q)-f)
          + b_{x-w}(f(\cdot+p)-f)\right].
$$
仍以 $b$ 表带一对单位荷的净流均值，$p,q$ 用格点移位。给 $v=p$ 或 $q$，置 $u_v=(v\cdot\nabla)f(c)$，以截断梯度
$$
               d((y-c)\cdot u_v\,\eta_0(y-c))
$$
近似 $f(y+v)-f(y)$，$\eta_0$ 在单位球等于一，光滑紧支。按 Ward 及两向的 $\int n_i n_k\,d\sigma(n)=\delta_{ik}/3$，梯度项在格距极限中恰给
$$
             \frac{D r^2}{9}\big(\partial_i f_j(c)-\partial_j f_i(c)\big).
                                                                         \tag{4}
$$

把余测试乘一个在 $B(c,\eta)$ 等于一、支于 $B(c,2\eta)$ 的切口，先固定 $0<\eta<1/10$，再令 $r\ll\eta/D$。这部分按[壳上界 (6)](lower.md#大于二端间距的流壳)及该文 (8)，对平均漂移的代价至多
$$
       C_{D,f} r^2\left(r+
              \frac{\sum_{C_D r\le d\le 2\eta}d^2 G(c_1 d)}
                                     {rG(C'_D r)}\right)
                 \le C'_{D,f} r^2(r+\eta)                             \tag{5}
$$
于格距上极限，和取二进半径。最后令 $C_D$ 充分大以使用 $tG(t)$ 不增。常数独立于 $\eta$ 和 $\epsilon$。

## 小球外用一枚短偶极

余下测试 $U_v$ 与 $B(c,\eta/2)$ 正距分离，$\|U_v\|_\infty\le C_{D,f} r$。用与 $v$ 无关的固定分片，令每一片与该球之间可放入一张留有正距的坐标反射面。先看第一对 $x,y$，故测试为 $U_q$，与方向 $n$ 无关。由[净流与角流](../current/port.md#结论)，$b_{x-y}(U_q)$ 即归一后的磁点对的虚部与角流配对再除以 $\widetilde G_a(x-y)$，符号不影响上界。每一片角流向量的反射范数至多 $C_{\eta,D,f}r$。

在对 $n$ 和位置作带权平均时，先将磁点对向量在线性空间内相加，再作反射 Cauchy。固定 $r,\epsilon$ 先令格距趋零，再令 $\epsilon\downarrow0$。磁侧平均向量的范数趋向
$$
                  \frac{\|[B_i^r(c)]\|}{G(r)},
$$
$B_i^r$ 是[纯磁的短偶极](phase.md#纯磁的短偶极)。这直接由反射平方积分可见。各自两点距离在 $[r/2,2r]$，两侧保持正距，纯磁四点及二点分母局部一致收敛。格点取整和球面采样可以同时通过极限。角流端无须有向量极限。按该文 (5)，上式为 $o_\eta(r)$。第二对 $x,w$ 同理，用方向 $m$ 的 $B_j^{Dr}(c)$。因此整个外部误差为 $o_{\eta,D,f}(r^2)$。

在 (3) 中先取完格距和位置扰动两层极限，再除 $r^2$ 送 $r\downarrow0$，最后由 (5) 令 $\eta\downarrow0$。得到 (4) 中的旋度为零，矛盾。证明了 (1) 及其用 (2) 的版本。所有估计沿任意反设再取列都有效，故结论是下极限。

## 实相位的推论

若 $\sup_a\mathbb E X_a(f)^4<\infty$，则每个实 $s\ne0$ 都有
$$
       \liminf_{a\to0}\left\{
       \mathbb E e^{\mathrm i s X_a(f)}
           -\exp\big(-s^2\mathbb E X_a(f)^2/2\big)\right\}>0 .
$$
若不然，[相位到漂移](rank.md#四端漂移的缺陷)给 (3)。具体地，固定 $r,\epsilon$ 的四点位置平均有界密度，取极限后可用四端可加性。若格点取整落在球边界，用该文的逐面对漂移的上界，边界体积趋零。然后 (4)–(5) 及短偶极证明不变。这一步完全略去该文对 Fourier 子式的条件，直接由四端关系得到矛盾。
