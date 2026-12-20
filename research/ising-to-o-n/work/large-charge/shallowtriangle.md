# 一臂带生存权的同号三角与全尺度反射下界

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，取自由磁化率阈值 $\beta_\chi$ 的自由态。记 $z_i=e^{\mathrm i\theta_i}$，$|x|=|x|_\infty$，$Q_r=\{|x|\le r\}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\quad
 g(r)=G(re_1),\quad X_R=\sum_{Q_R}G,\quad Y_R=1+\sum_{j=1}^R jg(j).
$$
以下只使用所引各篇的格点估计，不假设四点 Wick 分解。

## 结论

沿全部整数半径，
$$
 \boxed{\qquad R g(R)Y_R\longrightarrow\infty .\qquad}             \tag{1}
$$
特别地，$Y_R/\sqrt R\to\infty$，$X_RY_R/R^2\to\infty$。两项分别用 $R^2g(R)\lesssim Y_R$ 和 $R^3g(R)\lesssim X_R$ 即可。[无穷根迹与首停增益 (3)](rootunconditional.md)已在 $\limsup_{|x|\to\infty}K(x)/G(x)^2>0$ 时证明 (1)。下文只须处理
$$
                \lim_{|x|\to\infty} K(x)/G(x)^2=0.                  \tag{2}
$$
在此条件下，[远端三角 (2)](fartriangle.md)给出
$$
 \frac{H_{ij}(y)}{G(i-y)G(j-y)}\longrightarrow0
       \qquad\big(\min(|i-y|,|j-y|)\to\infty\big) .                 \tag{3}
$$
若直接对首次失败的点使用 (3)，会丢掉浅层深度除以盒长这个小因子。下面在同一条链的前一臂保留折叠生存权，再取一个固定的辅助端作同号三角。为使两臂在做三角时用同一个图，先分别从外端走到根附近。

## 计一次普通访问

先在有限自由图上证明几条路径式。用 $J$ 表示当前耦合，$G^J,H^J$ 表示相应的二点、三点。$W_J(\gamma)$ 和 $W_J(\alpha,\xi)$ 是[普通链步列权 (3)](twotrail.md)，均除以该图真空配分，后者是在同一份流中指定两条链的端头配对。任给 $0\le T_i\le1$，置 $J_T=\sqrt T J\sqrt T$，$T(\alpha)=\prod_{i\in\alpha}T_i$，每次访问都计，包括两个端点。定义
$$
 M_T(u,v;y)=
 \sum_{\alpha:u\to y,\ \xi:v\to y}W_J(\alpha,\xi)T(\alpha).
$$
两枚位于 $y$ 的标签指定给两条链，故 $M_1=H^J_{uv}(y)/2$。

在这个和中，仅限制第一条链的步列属于 $E$ 或仅限制第二条属于 $E$ 时，相应的上界分别为
$$
 \left(\sum_{\alpha\in E}W_{J_T}(\alpha)\right)G^J_{vy},
 \qquad G^{J_T}_{uy}\left(\sum_{\xi\in E}W_J(\xi)\right).            \tag{4}
$$
第一式先抽走 $\alpha$，保留 $\xi$ 的二点由 Ginibre 去掉削弱。$T(\alpha)W_J(\alpha)\le W_{J_T}(\alpha)$ 由[生存切路 (7)](../sector/fold.md)的配分比单调性得出。第二式先抽走 $\xi$，对剩余图的第一条链先吸收 $T$，再由 Ginibre 去掉 $\xi$ 产生的削弱。抽走时另一条链端点上产生的额外因子均至多一。

令 $N_T(u,v;y)$ 为从 $u$ 到 $v$ 的普通链经过 $y$、在首次到 $y$ 前每次访问都乘 $T$ 后的步列权总和。若 $T_y=1$，则
$$
 N_T(u,v;y)\le C\left[M_T(u,v;y)\,G^{J_T}_{uy}G^J_{vy}\right]^{1/2}.
                                                                    \tag{5}
$$
按首次到达切开，反读后段，所得两条步列可恢复输入。设原步列在 $y$ 出现 $k$ 次，切开后多一次。在[步列权公式](twotrail.md)中，边权不变，配对阶乘损失 $k+1$，真空比的损失至多 $e^{6\beta_\chi}$，因为只变动 $y$ 的单点参数，将它从一改成零也至多损失此常数。第一臂的生存权恰是 $T(\alpha)$。对 $k+1$ 用 Cauchy–Schwarz。由 (4) 分别控制两臂在 $y$ 的访问次数平方的加权和，各至多 $C G^{J_T}_{uy}G^J_{vy}$。事实上单条链的次数不超过入射边总重数加二，而[有源重数指数矩 (3)](shellpower.md)对全部削弱图一致。故有 (5)。

## 保留第一臂的生存权

固定非零位移 $p$，置 $t=y+p$。取 $h>|p|+2$，再取 $m>4h$。要求 $J$ 在 $y+Q_m$ 中是原临界耦合，$T$ 在该盒内恒一，$u,v$ 都在该盒外。用 $M_T^{\rm in}$ 限制两条链各自从首次进入 $y+Q_h$ 后一直留在 $y+Q_m$ 直到终止。若 $h$ 依赖 $p$ 取得充分大，则
$$
 \boxed{\quad
 M_T^{\rm in}\le
 \frac{C}{G(p)}
 \left[ H^{J_T}_{ut}(y)G^J_{vy}
           +G^{J_T}_{uy}H^J_{vt}(y)\right].
 \quad}                                                           \tag{6}
$$
常数不依赖 $p,h,m,T$。

证明时将两个外段都读到各自首次进入 $y+Q_h$，停在新到达的 $w,z$，尚未在此读新配对。读段留下的削弱分别记为 $r,s'$，各自在内盒恒一。写 $J^r=rJr$，连续标记保留在外段的测度中。记在任一耦合 $B$ 上抽走从起点至首次入盒的外段 $a$ 的系数为 $d\lambda_B(a)$，包括入步，不包括入盒点的新标记。按[普通链逐步删除](../sector/fold.md)及[指定标签的首达分解](firstsurface.md)，它是沿段每次出发时当前边强的一半与标记积分之积，乘上最终真空配分除以初始真空配分。当前边强已乘此前标记产生的点因子。每步把新点因子乘在出发点，未读的外部标签也各乘相应的点因子。两种读取顺序给同一个外段步列与最终点因子的联合测度。确切地说，保留另一臂起点因子，在同一点的 $k$ 次出发上按实际读取顺序标号 $1,\ldots,k$。将真空比望远镜相消后，每次出发所需的入、出半边各带先前标记的平方根因子，入半边若为第二臂的外腿则正用上述起点因子。因此该点标记的权是 $\prod_{j=1}^k s_j^{k-j}\,ds_j$，最终点因子是 $\prod_{j=1}^k\sqrt{s_j}$。两者只看总次数，不看步列分属哪条臂。这里按读取次序重新编号标记，未把标记绑定在单条臂上交换顺序。

设 $a$ 是第一外段，$b$ 是第二外段，$T(a)$ 计第一段各出发点。先读 $a$ 时，因第二臂起点 $v$ 可能被经过，另有至多一的因子 $r_v$。$w,z,t,y$ 都在内盒，均不产生端点损失。两个余段的耦合为 $J^{rs'}$。它们只走在 $y+Q_m$ 中，故可用 $J_T^{rs'}$ 放大这两条指定步列的权。确实，步列上的边强不变，余真空配分比在降低外部耦合时只增大。然后去掉留盒限制，余段权和至多为 $H^{J_T^{rs'}}_{wz}(y)$。这一步只修改余段的耦合，外段系数保持不动。

在 $B=J_T^{rs'}$ 中用[同号三角 (3)](collisionlimit.md)，
$$
 H^B_{wz}(y)G^B_{yt}
 \le H^B_{wt}(y)G^B_{yz}+G^B_{yw}H^B_{zt}(y).
$$
分母由 $y+Q_h$ 的自由二点从下控制，固定 $p$ 后取 $h$ 充分大，有 $G^B_{yt}\ge G(p)/2$。以下对两个乘积用不同顺序求和。

* 第一项先抽 $a$，系数至多 $T(a)d\lambda_J(a)d\lambda_{J^r}(b)$。由 Ginibre，将两个核放大为 $H^{J_T^r}_{wt}(y)G^{J^{rs'}}_{yz}$。先把 $b$ 与第二个核拼回，得到 $G^{J^r}_{vy}\le G^J_{vy}$。又有 $T(a)d\lambda_J(a)\le d\lambda_{J_T}(a)$，因 $T_w=1$ 且配分比在削弱时只增。故把 $a$ 和第一个核拼回得至多 $H^{J_T}_{ut}(y)$。
* 第二项先抽 $b$，系数至多 $d\lambda_J(b) T(a)d\lambda_{J^{s'}}(a)$。核放大为 $G^{J_T^{rs'}}_{yw}H^{J^{s'}}_{zt}(y)$。用 $T(a)d\lambda_{J^{s'}}(a)\le d\lambda_{J_T^{s'}}(a)$，先拼回 $a$ 得 $G^{J_T^{s'}}_{uy}\le G^{J_T}_{uy}$。再拼回 $b$ 得至多 $H^J_{vt}(y)$。

拼回三点核时，辅助腿 $t$ 在内盒，不受外段标记影响。两枚 $y$ 标签可任意配给两条正腿，正好对应整个三点核。每条来自盒外的腿必有唯一的首次入盒，故没有乘入球面访问次数。这就证明了 (6)。

## 浅层平均

取 $u=0$，$s=\lfloor R/4\rfloor$，镜面 $P=\{x_1=s\}$，内侧为 $x_1<s$。记
$$
 D=\{y:d\le s-y_1<2d,\ |y_2|,|y_3|\le s\},\qquad
 B_d=g(\lfloor R/32\rfloor)d/R,\qquad d\le R/80 .
$$
在包含普通图的更大的反射对称自由盒中，用[折叠真空](../sector/fold.md)独立抽两份参数 $t^1,t^2$，令 $T=t^1t^2$，面上及另一侧均为零。普通图取原模型的自由盒。对每个 $R$ 取 $|v|\ge10R$ 足够大，使 $G(v-x)\le 2G(v)$ 于 $Q_{2R}$，可用[固定平移比](densityfree.md)。始终先固定 $R,d,v$ 和其余几何参数取各自由盒穷竭。

下面证明
$$
 \boxed{\quad
 \limsup_{\rm box}\sum_{y\in D}\mathbb E_T N_T(0,v;y)
          = o(1)\,|D|B_d G(v) \qquad (d\to\infty).
 \quad}                                                           \tag{7}
$$
小阶在所列范围内一致。由[浅层差分](foldcharge.md)与折叠估计，
$$
 \limsup_{\rm box}\mathbb E_T G^{J_T}_{0x}\le C B_d
                                                                    \tag{8}
$$
于 $D$ 的任意固定宽度增厚内成立，$d$ 足够大。确切地说，折叠估计直接控制的是 $\sqrt{T_0T_x}\,G^{J_T}_{0x}$。具体地，当 $|x|>2$ 时，单链从两端各读一步，去掉这些步造成的削弱，得
$$
 G^{J_T}_{0x}\le C\sum_{a\sim0,\ b\sim x}
       \sqrt{T_aT_b}\,G^{J_T}_{ab}.
$$
各项丢掉一份折叠后期望在盒极限下至多为 $G(a-b)-G(a-\vartheta_P b)\le C B_d$。这一证明对单份、两份都适用，后面也在单份时用 (8)。

称 $y$ 处两份参数在 $y+Q_m$ 内都恒一为好事件，$m$ 先固定。对任一份，其坏事件的概率上极限至多 $C_m g(d)$，由[触面概率 (5)](../sector/residue/fold-moment.md)逐点求和即可。坏事件上丢掉该份，保留另一份生存。按[首停切路 (4)](stopcluster.md)在进入 $y$ 的边上切开，得到
$$
 N_{t^i}(0,v;y)\le C\sum_{x\sim y} G^{J_{t^i}}_{0x}G^J_{yv}
$$
而不要求 $t^i_y=1$。由独立性和 (8)，坏事件对 (7) 的贡献已是所需小阶。

在好事件上，由 (5)、(8) 与 Cauchy–Schwarz，只须证明
$$
 \limsup_{\rm box}\sum_{y\in D}\mathbb E_T
                 [\mathbf1_{\rm 好} M_T(0,v;y)]
       \le o(1)\, |D| B_d G(v)
$$
其中小阶允许依次选择 $p,h,m$ 后取得。先估计 (6) 的留盒限制丢掉了多少。若某臂从首次进入 $y+Q_h$ 后又离开 $y+Q_m$，逆读该臂会先经过某个 $a\in y+\partial Q_m$，再经过 $b\in y+Q_h$。由 (4) 只需在单臂上估计。对 $L=J_T$ 或 $J$，从 $y$ 向 $i=0$ 或 $v$ 逆读的单臂有序经过 $a,b$ 的质量至多
$$
 C G^L_{ya} G^L_{ab} G^L_{bi} .
$$
确实，先读到首次抵达 $a$，再读到此后首次抵达 $b$。每次的首次抵达系数之和至多为相应二点的常数倍，因为将抵达点作为终点并立即停止时，停止项至少为 $e^{-6\beta_\chi}$，见[单点删减 (3) 的证明](deletion.md)。去掉前段造成的削弱只会增大二点。前两个核各至多 $g(\lfloor m/2\rfloor)$。对第一臂，末核取 (8)，第二臂的无限体积极限至多 $2G(v)$。结合 (4) 另一臂的因子，两个例外合计至多
$$
 C_h m^2 g(\lfloor m/2\rfloor)^2 |D| B_d G(v)
$$
于自由盒上极限下成立。固定 $h$ 令 $m$ 大时该系数趋零，由[红外振幅为零 (1)](residuezero.md)。

现在处理 (6)。由[浅层吸收的局部源比 (3)](absorbedroot.md)，对固定 $p$，
$$
 \limsup_{\rm box}
 \frac{1}{|D| B_d G(p)}\sum_{y\in D}\mathbb E_T H^{J_T}_{0,y+p}(y)
       \le C h_\infty(p)+o_p(1),\qquad
 h_\infty(p)=\lim_{|w|\to\infty}\frac{H_{p,w}(0)}{G(p)G(w)} .
$$
这里使用 (8)，$o_p(1)$ 指 $p$ 固定、$d\to\infty$。同一单端极限给
$$
 H_{v,y+p}(y)\le 2G(v)G(p)\big(h_\infty(p)+o_p(1)\big)
$$
于 $D$ 内一致成立。代入 (6)，可将好事件指示去掉作上界。因此先令 $d\to\infty$，好事件上 $M_T$ 之和除以 $|D|B_dG(v)$ 后的上极限至多为
$$
             C h_\infty(p)+ C_h m^2 g(\lfloor m/2\rfloor)^2 .
$$
先由 (3) 取 $p$ 使第一项任意小，随即固定可用的 $h$，再取 $m$ 使第二项任意小，最后取充分大的 $d$。坏事件的估计对这些固定参数成立。这样证明 (7)。

## 首次失败

取 $Q_s$ 六个面，每面取三份独立折叠，各面也独立。在从 $0$ 到 $v$ 的独立普通链上每次到点按固定次序试验各份，成功概率为该点相应参数。最迟到达盒面即失败。固定致停面 $P$ 及致停的那一份。若停在 $y$，则这份的触面集含 $y$，另外两份至少在首次到达 $y$ 以前全部生存。由独立性，$y$ 的贡献上界为
$$
               \Pr\{y\text{ 属于致停份的触面集}\}
                      \ \mathbb E_T N_T(0,v;y) ,
$$
其中 $T$ 取同面其余两份。这里取首次到达 $y$，即使原来的失败发生在重访时也成立。写 $j$ 为 $y$ 到 $P$ 的深度。前因子在盒极限至多 $2g(2j)$，面上直接用一。

对浅层按 $d\le j<2d$ 分组，取 $d$ 为二进数且 $d\le R/80$。由 (7)，每组除以普通链总质量 $G(v)$ 后至多
$$
       o_{d\to\infty}(1)\, C Rg(\lfloor R/32\rfloor)\, d^2 g(d).
$$
故大 $d$ 的各组总和可以压到 $R g(\lfloor R/256\rfloor)Y_R$ 的任意小倍数，因为 $\sum_{d\le R,\ d\ {\rm 二进}}d^2g(d)\lesssim Y_R$。固定有界的深度连同面上首停，直接在入边切开、保留一份生存，按[首停浅层估计 (5)](stopcluster.md)合计为 $O(Rg(\lfloor R/32\rfloor))=o(1)$。

剩余点有 $j\ge R/80$。丢弃全部生存条件，普通链访问 $y$ 的权正好是 $H_{0v}(y)$，见[单访换向](../switch/visit/ordinary.md)。对任意 $\varepsilon>0$，由 (3) 取固定 $L$，当 $|y|\ge L$ 时该权至多 $2\varepsilon G(y)G(v)$，其余有限点用 $2G(y)G(v)$。所以深层除以 $G(v)$ 后合计至多
$$
 C g(\lfloor R/256\rfloor)(X_L+\varepsilon X_R)
 \le o_{R\to\infty;L}(1)+C\varepsilon Rg(\lfloor R/256\rfloor)Y_R ,
$$
最后用 $X_R\le C R Y_R$。这也包括在起点的失败。对六面与三份求和，只付固定常数。由总失败概率为一，先固定 $\varepsilon$ 与相应各门槛，再送 $R\to\infty$，得
$$
       1\le o_{R\to\infty;\varepsilon}(1)
                  + C\varepsilon Rg(\lfloor R/256\rfloor)Y_R .
$$
令 $\varepsilon\downarrow0$，再代 $R=256r$，用轴向单调给出的 $Y_{256r}\le C Y_r$，即得 (1)。

临界性经 (3)、浅层单端极限、红外振幅消失及另一分支的根相遇进入证明。所有生存试验只用独立的辅助自由盒。这里没有证明 $Y_R\lesssim X_R/R$，也没有从严格增益得到普通平方泡图的全尺度比较或扭转刚度上界。

