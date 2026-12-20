# Q1　只保留偶点横向自旋时的严格变温比较

固定 $N\ge3$，$J=[t_-,t_+]\Subset(0,\infty)$。将立方格分成偶点 $E$ 和奇点 $O$。在偶点写
$$
         s_i=(r_i\sigma_i,u_i),\quad
         r_i=|X_i|=\sqrt{1-|u_i|^2},\qquad
         c_j=\left|\sum_{i\sim j}u_i\right|\quad(j\in O).
$$
因此只用每个偶点的一个纵向振幅和每个奇点的一个横向邻和长度。以下记录 $w=(r,c)$ 也可以是任意取值于 $[0,1]^E\times[0,6]^O$ 的数表。给定偶点横投影，在零场把奇点全部积分掉，偶点符号的权为
$$
 \prod_{j\in O}\Phi_N\!\left(t\sqrt{c_j^2+
                     (\sum_{i\sim j} r_i\sigma_i)^2}\right),
 \qquad \Phi_k(v)=\int_{S^{k-1}}e^{v s^1}\,d\sigma_{k-1}(s).          \tag{1}
$$
无限格取任意有限 $D\subset E$，只乘邻接 $D$ 的奇点因子，$D$ 外符号全为正。以 $M^D_a(t,w)$ 表示 $a\in D$ 的符号均值。

**定理。** 有常数 $\kappa,\gamma>0$ 只依赖 $N,J$。对 $t_-\le\alpha<\theta\le t_+$，令 $\Delta=\theta-\alpha$。只要
$$
           r'_i\ge e^{-\kappa\Delta}r_i,\qquad
           c'_j\le c_j+\kappa\Delta,                                 \tag{2}
$$
在所涉及的位置成立，就有
$$
   \boxed{\qquad r'_a M^D_a(\theta,w')\ge
          e^{\gamma\Delta} r_a M^D_a(\alpha,w).\qquad}               \tag{3}
$$
同样，对偶周期图两个不同偶点 $a,b$，有
$$
 r'_a r'_b\langle\sigma_a\sigma_b\rangle_{\theta,w'}
 \ \ge\ e^{\gamma\Delta}r_a r_b
                      \langle\sigma_a\sigma_b\rangle_{\alpha,w}.     \tag{4}
$$
这允许振幅和横向邻和同时向不利的方向变动。常数与距离、区域及记录无关。这里积分掉了奇点，与[双平面反例](plane.md)中固定几乎全部振幅的条件方式不同。

## 一　奇点的一维积分

在奇点写 $b_j=t|X_j|$。给定它们，纵向符号系统（含奇点的符号）是边强 $r_i b_j$ 的铁磁 Ising，固定边界符号为正。奇点变量的基权略去与 $b$ 无关的因子后为
$$
 W_{t,c}(b)=(t^2-b^2)^p\Phi_{N-1}(c\sqrt{t^2-b^2})\mathbf1_{0<b<t},
               \qquad p=(N-3)/2 .                                   \tag{5}
$$
这是球面单坐标密度乘给定该坐标后横向角积分。基权之积还须乘纵向符号配分 $Z(r,b)$。对于 (4)，用整体反转把 $b$ 点的符号固定为正，二点就化为另一点的单点均值。以下用 $b_j$ 仅指连续变量。

记给定 $b_j$ 全表后的根符号均值为 $m_a$。它随 $r_i,b_j$ 各自非降，包括在正边界的 $r_i$，这由符号 Griffiths 不等式给出。$Z$ 对所有这些变量对数超模，因为混合偏导为非负的边间协方差之和，另加可能的非负边均值。这里可用[双副本证明](../embedding/association/sandwich.md#两份不同场)。所以 $b$ 的联合律满足 FKG，增大任一 $r_i$ 时 $M_a$ 非降。以下还用到

* 给定 $b_j=b$，$G_j(b)=\mathbb E(m_a\mid b_j=b)$ 非降，因其余坐标的条件密度比随坐标非降。
* $b_j$ 的边缘正比于 $W_{t,c_j}(b)Z_j(b)$，$Z_j$ 为积掉其余变量的乘子，随 $b$ 非降，且 $\max Z_j/\min Z_j\le C$。这是因为只改六条有界边。单独改变第 $j$ 个基权时，$G_j,Z_j$ 都不变。

这些论证也允许把 (5) 中的 $t$ 改为逐点不同的参数，只要在同一个正紧区间内。所用连续 FKG 可以先对基权作有限网格求和再取极限。

## 二　同时改变端点和横向场

设在扩大后的固定参数范围 $t_-/2\le T\le 2t_+,\ 0\le c\le 13$ 内，沿参数 $s$ 有 $\dot T\ge1/2,\ \dot c\le\epsilon$，其中 $\epsilon>0$ 充分小。取 (5) 乘任意上述有界比的连续乘子后归一化为 $\mu$。对任意连续非降 $G$，只变化基权的导数满足
$$
        \frac{d}{ds}\int G\,d\mu
              \ge c_0[G(b_2)-G(b_1)],\qquad
            b_1=t_-/8,\quad b_2=t_-/4.                              \tag{6}
$$
常数对乘子一致。

置 $v=T^2-b^2,\ f=(\log\Phi_{N-1})'$。内部的对数导数为
$$
  \dot T\left(\frac{2pT}{v}
       +Tc^2\frac{f(c\sqrt v)}{c\sqrt v}\right)
                  +\dot c\,\sqrt v f(c\sqrt v).
$$
$f(x)/x$ 非增。把 $\Phi_{k}'(x)/x$ 和 $\Phi_k(x)$ 按 $x^2$ 展开，对应系数比为 $1/(k+2l)$，故其商非增。最后一项的系数随 $b^2$ 非增，且关于 $b^2$ 的导数一致有界，由 $f$ 单调及在零点的奇解析性可见。

若 $p>0$，第一项关于 $b^2$ 的增速有统一正下界，故整个对数导数也有此性质。端点密度为零，内导数的边界幂次 $p-1>-1$ 可积。于是导数为协方差。取两独立样本，一份在 $[0,b_1]$，另一份在 $[b_2,3t_-/8]$，即得 (6)。两区间的概率都有一致正下界。若 $p=0$，移动端点另给
$$
   \dot T\,\frac{Z_j(T)}{\int_0^T W_{T,c}(b)Z_j(b)\,db}
                             [G(T)-\mathbb E_\mu G] .
$$
方括号前有一致正下界。内部协方差的负部至多 $C\epsilon[G(T)-\mathbb E_\mu G]$，因仅 $\dot c>0$ 的部分可不利，其系数有界。利用 $[0,b_1]$ 的概率下界再得 (6)。这些导数也可先在固定区间内用积分差商验证。

## 三　严格增益来自根的六条边

现在对全部基权同时按第二节变化，$r$ 固定。令 $\langle\cdot\rangle^\circ$ 表示给定连续变量后删除根 $a$ 的符号系统，$m_j^\circ=\langle\sigma_j\rangle^\circ$，$H=\sum_{j\sim a}J_{aj}\sigma_j$，$J_{aj}=r_a b_j$。有
$$
 m_a=\frac{\langle\sinh H\rangle^\circ}{\langle\cosh H\rangle^\circ}
      \le C\sum_{j\sim a} J_{aj}m_j^\circ,\qquad
                  \partial_{J_{aj}}m_a\ge c\,m_j^\circ .             \tag{7}
$$
第一式可把 $\sinh H$ 展成奇数邻点的单项式。每份奇单项式的均值不超过所含单点均值之和。事实上把固定正号合成一顶点，每条符号边用
$e^{-J}+(e^J-e^{-J})\mathbf1_{\{\sigma_i=\sigma_j\}}$
展开。给定所选边后，除固定簇外的各簇独立均匀取号。奇单项式若有非零条件均值，至少一个所含点在固定簇内。系数中的 $\tanh J_{aj}\le J_{aj}$ 和有界度数给出第一式。

第二式对商求导，分子为两个独立删点副本 $\sigma,\tau$ 下
$$
 \left\langle\frac{\sigma_j+\tau_j}{2}
                  \cosh(H(\sigma)-H(\tau))\right\rangle^{\circ\otimes2}.
$$
给定两份符号相同的点集，和与差分别在该集及补集上，是两份独立的铁磁符号系统，只有前者带正边界。于是此期望至少为 $m_j^\circ$。分母 $\langle\cosh H\rangle^{\circ\,2}$ 一致有界，得 (7)。

在 $j\sim a$ 处，由条件单调性可先把其余 $b$ 放在 $b_j=b_1$ 的条件律下，再比较 $b_2$ 和 $b_1$。只保留边 $aj$ 的增量，用 (7) 得
$$
 G_j(b_2)-G_j(b_1)\ge
    c r_a\,\mathbb E[m_j^\circ\mid b_j=b_1]\ge c' r_a\,\mathbb E m_j^\circ .
                                                                        \tag{8}
$$
最后一步的细节是，其他连续变量的条件律在 $b_j=b_1$ 与任一可取值之间密度比一致有界。且保持其余连续变量不动，删根图中 $m_j^\circ(b_1)\ge c m_j^\circ(b)$。为此把固定正号当作公共点作零场高温展开，约掉所有 $\cosh$。二点分子和配分分母各为边 $\tanh$ 的非负多仿射式，最多六个权变动。从 $b\ge b_1$ 降到 $b_1$，每个非零变动权至少保留固定比例，分母不增。$b<b_1$ 直接用单调性。若该均值为零亦不需除法。

将 (6) 对各基权相加，只保留根邻点，由 (7)–(8) 得
$$
                         \frac d{ds}M^D_a\ge c_* M^D_a .              \tag{9}
$$
所有估计在有限图进行，$c_*$ 仅依赖 $N,J$。同时求导可先令每个积分变量为自身上端点乘单位区间变量，所得参数积分可微，故导数即各单项贡献之和。

## 四　用温差支付记录的变动

沿 $0\le s\le\Delta$ 取
$$
 T(s)=(\alpha+s)e^{-\kappa s},\qquad
 \widetilde c_j(s)=(c_j+\kappa s)e^{\kappa s}.
$$
$\kappa$ 足够小时满足第二节的范围和速度条件。按 (9) 积分。终点再把 $\widetilde c_j$ 降到 $c'_j e^{\kappa\Delta}$，这使符号均值不减，因 $\partial_c\log W$ 随 $b$ 非增。最后把 $r_i$ 提高到 $e^{\kappa\Delta}r'_i$，也使均值不减。这一步中 $r_i$ 只是有界的符号边系数，可超过一。此时换元 $b_j=e^{-\kappa\Delta}b'_j$，基权恰为 $(\theta,c'_j)$ 的基权乘常数，边强恰为 $r'_i b'_j$。计入读数中的一个或两个振幅，取 $2\kappa<c_*$，可取 $\gamma=c_*-2\kappa$，得到 (3)–(4)。

同样的单调性也给出 $D$ 增大时根符号均值下降。具体地，先取较大集，在新放开的偶点加正场至无穷即为小集的边界。给定奇点连续变量时用符号单调性，另有符号配分比随奇点变量非降，由 FKG 传递。与小集不相邻的固定外部因子归一化后消失。故
$$
      F_t(w)=\lim_{D\uparrow E}r_0 M^D_0(t,w)
$$
存在，(3) 对该读数成立。这里每个有限区域的正边界都是**偶点符号**边界，并不把原自旋钉在同一个方向。实际投影律的比较另需证明。
