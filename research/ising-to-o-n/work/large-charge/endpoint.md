# 在二点衰减端点去掉全部尺寸对数

三维最近邻铁磁 XY 取 $\beta=\beta_\chi$，全格用自由穷竭。设零场点积为 $G$，正场沿第一自旋分量，记
$$
 M=M(h),\quad K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,
 \quad \chi=M/h,\quad \xi^2=\frac{1}{2\chi}\sum_x x_1^2K_h(x),
 \quad \rho=hM\xi^2,\quad Q=hM\xi^3 .
$$
$m=m_T(h)$ 为 $K_h$ 沿第一空间坐标的指数质量，$w=1/(m\xi)$。距离取最大模。

## 结论与假设

在以下**两项附加条件**下，
$$
          \limsup_{h\downarrow0} Q(h)<\infty,
          \qquad G(x)\le C(1+|x|)^{-3/2},                            \tag{1}
$$
有
$$
 \boxed{\quad \sup_{0<h<h_0} w(h)<\infty,\qquad
               m_T(h)\asymp h^{4/9}.\quad}                          \tag{2}
$$
于是对题设长 $2R+2$、横截面 $B_R=[-4R,4R]^2$、自由侧壁的两固定端柱，及其真实零场传递能量，
$$
 \boxed{\quad
 \sup_R\mathcal T_R<\infty,\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^3,\qquad
 E_q(R)\ge c |q|^{3/2}/\sqrt{|B_R|}
      \quad (1\le|q|\le |B_R|).
 \quad}                                                               \tag{3}
$$
压强界取充分小的 $|\mu|$。常数可依赖 (1) 的两个上界，不能把 (1) 当作临界模型的已证性质。相较[远端磁化的带对数估计](farfield.md)，(3) 在这些相同条件下已允许先固定任一正整数 $q$，送 $R\to\infty$，再让 $q\to\infty$。

证明以[实场变化与访问集中](cluster.md)和[缓变配分代价](smoothfield.md)为基础。直接将整道弱场层带留在系统中不能控制无限横截面的界面代价。这里只在路径访问过的少数盒附近保留弱场，对盒子在横向的位置也作计数。计数所花的指数率由弱场质量的**绝对常数倍**控制，即使随后取很大的固定场比也不变。

## 第一步，弱场路径上的位置编码

由[远端磁化的预备估计](farfield.md)，(1) 给
$$
 M\asymp h^{1/3},\qquad \chi M^2\asymp1,\qquad
 \xi\asymp h^{-4/9},\qquad \rho\le C/\xi .                          \tag{4}
$$
具体地，正场二阶矩所在的半径 $C\xi$ 内至少有一半横向质量，$2K_h\le G$ 给 $\chi\le C\xi^{3/2}$。于是 $M^3\le Ch$，反向由[临界磁化下界](../lee/transverse.md)。再由 $Q$ 有界得其余各式。

固定 $h$，按[吸收过程](absorption.md)从原点出发，终点记 $Z$。路径在足够大自由盒内运行，先固定 $h,t$ 后送盒穷竭。记 $z_n,p^n,\ell_n=m_{p^n,h}(z_n)/M$ 为到达时的位置、此前的削弱参数和当前磁化比。对任何实际时刻，给定此时信息 $\mathcal F_n$，由[远端实场估计 (5)](cluster.md)，对所有 $r\ge \xi$ 有
$$
 \Pr(|Z-z_n|>r\mid\mathcal F_n)
             \le \frac{C}{\ell_n}\sqrt{\xi/r}.                     \tag{5}
$$
这是在该估计中取 $u=(\xi/s)^{3/2}$，其中 $s=\lfloor r/5\rfloor$，并用 (4)。$r\le10\xi$ 直接放大常数即可。

给定 $0<\varepsilon\le1/2$，取 $s=\lceil K\xi\rceil$，其中 $K$ 足够大，可依赖 $\varepsilon$ 和 (1)。从第一处 $\ell_n\ge\varepsilon$ 的位置起记录中心 $x_1$。盒充分大时此点为原点。每次记录了 $x_i$ 后，下一次只在遇见距 $x_i$ 超过 $12s$ 且 $\ell_n\ge\varepsilon$ 的位置时才记录 $x_{i+1}$。记这些停时为 $\sigma_i$，总数为 $k$。所有高磁化位置被这些中心加 $Q_{12s}$ 覆盖，这里 $Q_r=[-r,r]^3$。

在 $\sigma_i$ 有限时，由 (5)，对 $v\ge12$ 有
$$
 \Pr(\sigma_{i+1}<\infty,\ |x_{i+1}-x_i|>vs\mid\mathcal F_{\sigma_i})
      \le C(\varepsilon\sqrt K)^{-1}v^{-1/2}.
$$
因为一旦下一个中心出现，按该时刻条件概率至少一半，终点在它的 $vs/2$ 邻域内。用塔式法则后，在当前中心应用 (5) 即得。包含最小距离 $12s$ 的情形，故增大 $K$ 可使
$$
 \mathbb E\left[
 \mathbf1_{\{\sigma_{i+1}<\infty\}}\,
 e^{1/4}(1+|x_{i+1}-x_i|/s)^{1/4}
 \mid\mathcal F_{\sigma_i}\right]\le1/2 .
$$
逐次迭代并对最后中心的序号求和，得
$$
 \mathbb E\exp\left(\frac14
 \left[k+\sum_{i<k}\log(1+|x_{i+1}-x_i|/s)\right]\right)\le 2e^{1/4}.
$$
在盒穷竭后 $\Pr(Z_1\ge t)=\exp[-mt+o(t)]$。故以趋一的远端条件概率有
$$
 k+\sum_{i<k}\log(1+|x_{i+1}-x_i|/s)\le12mt .                          \tag{6}
$$
同样由 (5) 以外的[立即吸收几何尾](absorption.md)可同时要求总访问次数至多 $C\chi mt$，并由立方对称及平面谱尾要求 $|Z|\le 2t$。

用逐坐标向下取整的 $y_i=\lfloor x_i/s\rfloor$，$y_1=0$，则
$k+\sum_{i<k}\log(1+|y_{i+1}-y_i|)\le C mt$，$C$ 是绝对常数。故可能的有序列表总数至多
$$
                               e^{C_*mt} .                             \tag{7}
$$
确实，对各步位移按 $(1+|y_{i+1}-y_i|)^{-4}$ 赋权，在三维总和有限，且 $k\le12mt$，每个合格列表的权至少 $e^{-4Cmt}$。调整常数吸收长度求和即可。这里 $C_*$ 不依赖 $K,\varepsilon$ 和下面的 $B$。

## 第二步，改变场而保留一组路径

反设存在一列 $h\downarrow0$ 使 $w\to\infty$。固定 $B>1$，设 $H=Bh$，$h$ 充分小时 $H\le1$。稍后选取 $B$。给每个列表确定一组纵场 $a$，使 $h\le a\le H$，且在每个 $s y_i+Q_{20s}$ 内为 $h$。先给出任何这种场都满足的路径比较。

一条完整的横向开路，连同其径向标记，在场从 $h$ 改为 $a$ 时对核的权比为
$$
 \exp\{P(p^{\rm end})-P(\mathbf1)\},\qquad
 P(p)=\log Z_p(a)-\log Z_p(h).
$$
此处 $p$ 图的边为 $\beta p_xp_y$，实际场也乘 $p$。对低磁化时刻 $\ell_n<\varepsilon$，按[整条路径比较](cluster.md)，沿本步所降坐标积分，$P$ 的损失至多 $C_B M^2\varepsilon$。对其它时刻，距某 $s y_i$ 至多 $13s$，故 $z_n+Q_{6s}$ 中场未改。由[远处增场对普通边的影响 (4)–(5)](holes.md)，损失至多 $C_B M^2\sqrt{\xi/s}$。这里使用 (4) 给 $d_s\le C\sqrt{\xi/s}$。因此在上一步的好记录上
$$
 P(\mathbf1)-P(p^{\rm end})
     \le C_B\chi M^2(\varepsilon+K^{-1/2})mt\le mt.                    \tag{8}
$$
先固定 $B$，再取 $\varepsilon$ 足够小，最后取 $K$ 足够大，包括第一步的要求。由 (4)，这些选择都不依赖 $h,t$。

在 $Z_1\ge t$ 的齐次场 $h$ 吸收律中，完整路径权正比于横向核尾和中的各项。按 (7) 在好样本中选取一个列表，再在 $|Z|\le 2t$ 的至多 $(4t+1)^3$ 个候选中选一个终点 $v$。以 (8) 比较两组场的相同路径，得到某组列表及终点满足
$$
 K_a(0,v)\ge \exp[-(C_*+2)mt-o(t)],\qquad v_1\ge t .                  \tag{9}
$$
此处先在有限盒上用好样本至少占远端事件的一半，再取全格极限。固定 $h,t$ 时列表及终点选择有限，可先对候选核取最大值，故不要求条件路径律在无限格上收敛。以下 $a$ 将只在有限区域与 $H$ 不同。多项式及固定场的常数都已计入 $o(t)$。

## 第三步，控制快速移动的代价

取充分小的绝对常数 $\lambda>0$，令 $l=\lfloor\lambda/m\rfloor$。沿反设的场列有 $s/l\to0$。对每个 $c_i=s y_i$，取横向支撑 $|y-c_i^\perp|\le20s$ 的柱，在柱内用时间函数
$$
 b_i(j,y)=\left(1-\frac{(|j-(c_i)_1|-20s)_+}{l}\right)_+ ,
$$
柱外取零。设 $a_{j,y}=H-(H-h)\max_i b_i(j,y)$，$f=a-H$。这是上一步允许的轮廓，且
$$
 \#\{j:f_j\not\equiv0\}\le k(40s+2l+1),\qquad
 \sum_{j,y}|f_j(y)-f_{j-1}(y)|^2\le C H^2 k s^2/l .                  \tag{10}
$$
末式用了两个最大值之差的平方至多各对应差平方之和。这使多个修改区域交叠时也不多付代价。

由 $k\le12mt$，先选 $\lambda$ 充分小，再沿反设列取 $h$ 充分小，(10) 首项至多 $t/4$。而
$$
 \chi\xi^2\sum_{j,y}|f_j(y)-f_{j-1}(y)|^2
       \le C B^2 k\rho s^2/l
       \le C_{B,K,\lambda} mt/w\le mt .
$$
倒数第二步用了 (4)。按[缓变配分比较 (2)](smoothfield.md)，在 $t$ 足够大时，对所有这些列表有
$$
                        K_a(0,v)\le\exp[-m_T(Bh)t/2+mt].
$$
与 (9) 比较，先送 $t\to\infty$，得
$$
                             m_T(Bh)\le 2(C_*+3)m_T(h).               \tag{11}
$$
关键是右侧常数与 $B$ 无关。所需 $h$ 多小可以依赖这个固定的 $B$。

## 矛盾与原柱

若 $w$ 无界，利用[正轴质量连续性](../lee/slit.md)及固定正场下的指数尾，可取趋零的场列满足 $w(h)\to\infty$ 且 $w(h)\ge w(h')$ 对 $h\le h'\le h_0$ 成立，只要在下端趋零的各紧区间内选最大值。于是对每个预先固定的 $B>1$，(4) 给
$$
 \frac{m_T(Bh)}{m_T(h)}
   =\frac{w(h)\xi(h)}{w(Bh)\xi(Bh)}\ge c B^{4/9}.
$$
取 $B$ 使 $cB^{4/9}>2(C_*+3)$，再按上述顺序选各参数，与 (11) 矛盾。由此 $w$ 一致有界，而平面正谱还给 $m\xi\le1$，证得 (2)。

由[正场屏蔽及真实柱纪录比较](length.md)，取 $m_T(h)=2|\mu|$ 时 $g_{\beta_\chi}(\mu)\le C |\mu|^3 Q(h)w(h)$，且大纪录满足 $\mathcal T_R\le C Q(h)w(h)$，后一式在 $m_T(h)=c_*/R$ 处取值。因此前两项成立。对 $1\le|q|\le |B_R|$，在 $E_q(R)\ge\mu q-|B_R|g_{\beta_\chi}(\mu)$ 中取与 $q$ 同号且 $|\mu|$ 为足够小常数乘 $\sqrt{|q|/|B_R|}$，得 (3) 的末式。

临界性用于 (4) 的磁化下界与横向长度发散，以及真实柱纪录的归约。一般有序相的点积不满足 (1)。本页消除了给定 (1) 后的全部尺寸对数，未证明该临界点实际具有 (1)。
