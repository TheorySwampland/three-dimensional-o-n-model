# 共用出口的极点 Gram 与多端整体删除

沿用[两出口删除](port-circle.md)的有限零场铁磁 XY 图。$D$ 为保留侧，$S$ 为删除侧，$B\subseteq S$ 为实际接入的出口集。将 $D$ 分成互相无边的块 $D_j$。每块只与 $S$ 上至多两个不同的点相邻，记该出口集为 $B_j$。不要求各块的出口对之间有分隔点，允许它们在 $S$ 内构成任意多的环。以下为研究推导，待独立复核。

## 结论

若 $B_j=\{s,t\}$，记
$$
 M_j=\min\left\{\sum_{i\in D_j}J_{is},\ \sum_{i\in D_j}J_{it}\right\}.
$$
设 $p_s\ge0,\ \sum_{s\in B}p_s=1$，并且对每块有两个出口时都满足
$$
  \boxed{\quad
   p_s/a+p_t a\ge1\quad\text{于全部 }
     a>0,\quad a+1/a\ge2\sqrt{1+(\pi/(2M_j))^2}.
  \quad}                                                              \tag{1}
$$
一个简明的充分条件是 $|B|\le 2\sqrt{1+(\pi/(2M_j))^2}$ 对每个这样的 $j$ 都成立，此时取均匀权即可。

对 $W=\sum_{i\in D}w_i z_i$，假设各个块内的 $w_i$ 实且同号，可以随块换号。则
$$
       \boxed{\quad
       \min_{h\in\mathbb R^B}\mathbb E\left|W-\sum_{s\in B}h_s z_s\right|^2
                             \le\mathbb E_D|W|^2 .
       \quad}                                                         \tag{2}
$$
例如有六个出口，若每一块到两个出口之一的总边强至多 $\pi/(4\sqrt2)$，就满足条件。只有零个或一个出口的块不对 (1) 施加限制。$B$ 为空时结论直接成立。

## 有限多项式与端点读数

使用[两变量铅笔](port-circle.md#一个两变量行列式)的近似。写 $r_s=\bar z_s$，$s\in S$。令 $L(\mathbf r)$ 为给定 $S$ 上全部角度时、各边用次数 $m$ 近似并积掉 $D$ 内角度后的未归一权。在单位圆上 $m$ 充分大时严格正，记此权下的概率平均为 $E$。$S$ 内的每条边只给两变量因子。对于 $D_j$ 的配分，若只有零个或一个出口则给常数，有两个出口 $s,t$ 时只依赖 $r=r_s/r_t$。故可用[成对的实根分解 (4)](port-circle.md#一个两变量行列式)把 $L$ 写成
$$
     L(\mathbf r)=c\prod_{\ell}
          \frac{(r_s+a_\ell r_t)(r_s+a_\ell^{-1} r_t)}{r_s r_t},
                   \qquad c>0,\quad a_\ell>0,\quad a_\ell\ne1 .        \tag{3}
$$
每个因子的 $s,t$ 取相应的两个出口或 $S$ 内边的端点。称每个一次因子为一枚标签，倒数对中的另一枚记为 $\gamma^*$。重根仍分别编号。只取一个给定出口对的边缘律，仍具相同的二变量实根性质。事实上直接从 (3) 先清分母，再对其余变量抽取次数，即得到非负系数实稳定多项式。$L$ 在单位圆上正且在同时取倒数下不变，故边缘 Laurent 多项式也有[同一分解](port-circle.md#一个两变量行列式)。

对标签 $\gamma$ 若其一次因子为 $r_s+a r_t$，定义
$$
              f_\gamma=(r_s+a r_t)^{-1},\qquad
              d_\gamma= E\,r_s r_t f_\gamma^2 .
$$
可从 $s$ 或从 $t$ 书写该标签。反过来写时参数变成 $1/a$，函数和读数分别乘 $a,a^2$。下面会证 $d_\gamma\ge0$。

## 共用一个端点时的逐项正性

固定 $s$，取所有含 $s$ 的标签，统一按 $r_s+a_\gamma r_t$ 书写。记 $P_s$ 为在 $L$ 律下到 $1/r_s$ 的正交投影。则
$$
 \boxed{\quad R^{(s)}_{\gamma\delta}=
 E\left[(I-P_s)f_\gamma\,\overline{(I-P_s)f_\delta}\right]\ \ge0,\qquad
     \sum_\delta R^{(s)}_{\gamma\delta}=a_\gamma d_\gamma .\quad}      \tag{4}
$$
特别对任意实系数 $b_\gamma$，
$$
  \left\|(I-P_s)\sum_\gamma b_\gamma f_\gamma\right\|^2
                       \le\sum_\gamma a_\gamma b_\gamma^2 d_\gamma.     \tag{5}
$$

为证明 (4)，从 (3) 展开每枚一次因子，按非负系数给各选择赋权，条件于每个顶点选中的次数正好抵消分母。以 $X_\gamma$ 表示标签 $\gamma$ 选中 $s$ 的指示。$\sum_\gamma X_\gamma$ 固定。记
$$
           q_\gamma=r_s f_\gamma,\qquad \pi_\gamma=E q_\gamma .
$$
各 $\pi_\gamma$ 都实。由 Fourier 抽取，$\pi_\gamma=\mathbb E X_\gamma$。若 $\gamma,\delta$ 为不同的标签，
$E q_\gamma q_\delta=\mathbb E X_\gamma X_\delta$。又有
$\bar q_\delta=1-q_{\delta^*}$。于是
$$
 R^{(s)}_{\gamma\delta}
        =-\operatorname{Cov}(X_\gamma,X_{\delta^*})
                         +\mathbf1_{\{\gamma=\delta^*\}} a_\gamma d_\gamma .
                                                                         \tag{6}
$$
最后一项来自 $q_\gamma(1-q_\gamma)=a_\gamma r_s r_t f_\gamma^2$。求行和即得 (4) 的等号。

对 $\gamma\ne\delta^*$，(6) 右边非负。确实，把每个一次因子中的 $r_s$ 分别改为独立变量，先对 $s$ 外所有点作次数抽取。$s$ 处总次数的条件随之自动满足，余式正是这些选择指示的多仿射生成函数乘常数。最初各个一次因子实稳定，次数抽取保持实稳定。将其余标记变量设一，得到 $A+B u+C v+Duv$，由实稳定性 $BC\ge AD$。这给出所需的两指示协方差非正。

对 $\gamma=\delta^*$，只须处理 $s,t$ 的二点边缘。令 $a=a_\gamma$，$b=1/a$。边缘关于 $r=r_s/r_t$ 的归一密度记为 $L_1(r)$。则
$$
 R^{(s)}_{\gamma\delta}
  =ab\,D_2\!\left(\frac{L_1(r)}{(r+a)(r^{-1}+b)}\right)\ge0 .
$$
这里先将两函数同乘 $r_s$，于是投影变成投影到常数，两个函数变成 $r/(r+a),r/(r+b)$。按两份圆周测度将协方差写成两差之积的期望的一半，就得到所写二阶 Toeplitz 行列式。其非负性由[倒数对的压缩与圆周递推](port-circle.md#压缩成一个点值)成立，那里证明了每一阶行列式的非负性。由此证得 (4)，并得到 $d_\gamma\ge0$。用 $2b_\gamma b_\delta\le b_\gamma^2+b_\delta^2$ 即得 (5)。

## 在两端分摊

现在各标签可独立选取书写的一端。对实数 $c_\gamma$，令 $\Pi$ 为到全部出口的 $1/r_s$ 线性张成的正交投影，只取两端均在 $B$ 的标签。则
$$
     \left\|(I-\Pi)\sum_\gamma c_\gamma f_\gamma\right\|^2
       \le \sum_\gamma\frac{c_\gamma^2 d_\gamma}
                               {p_s/a_\gamma+p_t a_\gamma}.             \tag{7}
$$
分母为零的标签要求系数零，并略去该项。确实，对 $c_\gamma f_\gamma$，令 $s$ 端承担比例 $u$，$t$ 端承担比例 $1-u$。先按所分担的端点分组，每组只用它自己的端点预测。以概率 $p_s$ 作 Cauchy–Schwarz，所得总误差平方至多为各组误差平方除以本组的 $p_s$ 后求和。对各组应用 (5)，翻转标签书写时使用 $f'_\gamma=a_\gamma f_\gamma,\ d'_\gamma=a_\gamma^2 d_\gamma$。于是每项的代价系数为
$$
        \frac{u^2 a_\gamma}{p_s}
                +\frac{(1-u)^2}{p_t a_\gamma}.
$$
其最小值就是 (7) 的分母的倒数。$p_s=0$ 或 $p_t=0$ 时将全部份额给另一端。未使用的端点或标签不需参加拟合。

## 回到条件角

给定 $S$ 上自旋，第 $j$ 块的读数分别记为
$$
     W_j=\sum_{i\in D_j}w_i z_i,\qquad
     m_j=\mathbb E[W_j\mid S],\qquad
     \Delta_j=m_j^2-\mathbb E[W_j^2\mid S].
$$
只有一个出口时 $m_j$ 为该出口的实常数倍，空出口时为零。对有两个出口的块按[两变量式 (5)](port-circle.md#一个两变量行列式)作逼近。每块取与 (3) 相同的边近似。若块内系数非正，先取反，最后将均值变号。用整体相位复原两个端点，$m_{jm}$ 模去实线性项后成为该块的 $\sum_\gamma c_\gamma f_\gamma$。在这个写法中
$$
      \sum_{\gamma\text{ 属于 }j} c_\gamma^2 d_\gamma
               \le E\,r_s r_t\Delta_{jm}\le E|\Delta_{jm}| .           \tag{8}
$$
这就是[角度投影 (8)](port-circle.md#简单极点的投影)中非对角项的估计。$s,t$ 的边缘可以含其余块的作用，约去该块的两个极点因子后仍有非负 Fourier 系数，所以论证不变。

现在核对 (1) 对近似极点的限制。给 $M_j$ 所对应的一端置相位 $-\exp(\tau)$，另一端置一，逆相位取其倒数。原配分中指数虚部的模至多为 $M_j|\sinh\tau|$。故当 $M_j|\sinh\tau|<\pi/2$ 时，实部积分严格正，配分没有零点。边的多项式逼近在每个有界 $\tau$ 区间上一致收敛。因而对该块的所有标签，
$$
            a_\gamma+1/a_\gamma
                    \ \ge\ 2\sqrt{1+(\pi/(2M_j))^2}-o(1).
$$
这用到了倒数对的对称性，书写方向无关。由 (1)，对有两出口的各块 $p_s,p_t$ 均严格正，故 (7) 中的分母在这些块上一致至少为 $1-o(1)$。

由 (7)、(8) 求和并取极限，得
$$
       \min_h \mathbb E\left|\sum_j m_j-\sum_{s\in B}h_s z_s\right|^2
                       \le \sum_j \mathbb E|\Delta_j| .
$$
均值、二次读数和角度边缘密度均一致收敛，极限出口 Gram 仍正定。条件于 $S$，各块独立。逐块用[任意平面场协方差及普通路径删除式 (2)](port-circle.md#归结为角度上的线性预测)，每块的条件方差平均加 $\mathbb E|\Delta_j|$ 至多为相应的自由方差，故得 (2)。

本页处理出口对可相交并形成回路的图，但使用了 (1) 的强度条件。若单块同时接入三个或更多出口，上述二变量极点展开没有直接提供所需的预测。
