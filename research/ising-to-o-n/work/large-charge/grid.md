# 实偏移与相位同时试探给出的线性能级上界

固定有限连通自由截面，三维最近邻 XY，时间步长为一，$\beta>0$。采用[割面相位试探](multiplicity.md)的记号。时间边中点的正算子为
$$
 B=e^{vQ/2}D^{1/2}e^{U+hX}D^{1/2}e^{vQ/2},\quad
 P=B/\lambda,\quad Pb=b,\quad\|b\|=1.
$$
其中 $Q$ 为整层旋转荷，$U$ 为层内能量，$X$ 为层余弦和，$D$ 为时间卷积，$\lambda=\lambda_{v,h}$ 为首值，$b$ 在 Fourier 基中为正。实偏移 $v$ 任意，纵场 $h>0$。$B$ 与原层上的 $e^{hX/2}e^{vQ}K e^{hX/2}$ 非零谱相同，见[两个传递位置](growth.md)。令
$$
 W=\log(\lambda/\lambda_{0,0}),\qquad J'=\partial_v^2 W,\qquad
 S=h\partial_h W,\qquad V=\|(Q-\partial_v W)b\|^2 .
$$
按重数将 $P$ 的特征值从大到小写成 $e^{-m_i}$，$m_0=0$，记 $g_i=1-e^{-m_i}$。

## 结论

有绝对常数 $c,C>0$，对正整数 $k$ 成立
$$
 \boxed{\begin{aligned}
 1\le k\le cV&\ \Longrightarrow\quad g_k\le C k S/V,\\
 J'g_1\min\{g_k,S_*\}&\le C k S_* \qquad (S_*\ge S).
 \end{aligned}}                                                        \tag{1}
$$
相比[只用相位 (1)](multiplicity.md)，第一式适用的级数从 $\sqrt V$ 提到 $V$，两式右端的 $k^2$ 都降为 $k$。用到的两个谱输入为
$$
 g_1 J'\le 2 V,\qquad
 2\langle Qb,(1-P)Qb\rangle\le S,                                      \tag{2}
$$
由该文 (4) 的 Ward 谱矩给出。

在题设临界自由侧壁取刚度纪录 $T=\mathcal T_R$ 足够大。用全格自由磁化定义 $H M(H)=T/R^3$，$0<h\le H/2$，$\epsilon=h/H$。在[平均荷](mean.md)的实区间 $I=[\alpha T,2\alpha T]$，以 $\partial_v W(v(p),h)=p$ 确定偏移，以下能级记为 $m_i(p)$。则
$$
 \boxed{\quad
 \frac1{|I|}\int_I (R m_1(p))\min(R m_k(p),\epsilon T)\,dp
          \le C k\epsilon .\quad}                                      \tag{3}
$$
特别取 $h M(h)=R^{-3}$。给定 $0<\eta,\delta\le1$，在一个长度至少为 $(1-\eta)|I|$ 的集合上，对每一个 $p$，以下两者至少有一个成立，

* $R m_1(p)<\delta\sqrt\epsilon$。
* 对 $1\le k\le c_{\eta,\delta}/\sqrt\epsilon$，同时有 $R m_k(p)\le C_{\eta,\delta} k\sqrt\epsilon\le1$。

第二支至少有 $c'_{\eta,\delta} T^{1/4}$ 个激发在 $1/R$ 以下，按重数计。这里的 $p$ 是倾斜有场态的平均荷，不能等同于零场整数扇区。

## 两个相邻割面

采用 Fourier 基，$q(n)$ 是基指标 $n$ 的总荷。将
$$
 b(n)P(n,n')b(n')
$$
视为概率权，记相邻两割面荷为 $q=q(n),q'=q(n')$，$d=q'-q$。这是时间无穷长平稳柱的两割面边缘分布，两个边缘都来自 $b^2$。对 $s\in\mathbb R$ 令 $\mathbb E_s$ 为按 $e^{s(q+q')}$ 倾斜后的期望。因 $P$ 实对称有 $\mathbb E_s d=0$。我们证明
$$
 \boxed{\qquad
 \mathbb E_s d^2\le e^{|s|}\mathbb E_0 d^2
      =2e^{|s|}\langle Qb,(1-P)Qb\rangle\le e^{|s|}S .
 \qquad}                                                             \tag{4}
$$
同时，$\mathbb E_s$ 下的 $d$ 是独立 Bernoulli 和作整数平移的极限，包括任意固定实指数矩及其导数。

先在两端自由的有限时间柱上，取两割面之前、中间、之后的三组顶点，记为 $A,C,D_1$。按正负约定使净源量分别为 $q,d,-q'$。从而 $e^{s(q+q')}$ 正好把前组净源按 $s$ 偏移，后组按 $-s$ 偏移，中间不动。按[割面实根逼近](interface.md)，清分母后有非负系数的齐次实稳定多项式。每组净源量是该组总次数减去常整数。给 $A,D_1$ 两组变量分别乘 $e^s,e^{-s}$，$C$ 组变量乘 $x$，固定其余原权重。所得一元多项式记为 $R_s(x)$。因非零根都是严格负实数，写成 $-r_i(s)$，参数 $p_i(s)=1/(1+r_i(s))$ 就给出 $d$ 的 Bernoulli 和表示，另有固定平移。

按大小排列后有
$$
 e^{-|s|}r_i(0)\le r_i(s)\le e^{|s|}r_i(0).
$$
确实，对 $C$ 外任一正坐标，增加它会使每个 $r_i$ 不减。可用[割面实根移动](crossing.md)中相同的留数论证。对该外坐标 $y$，$y\partial_y R/R$ 作为 $x$ 的函数把上半平面送到闭下半平面，由固定其它坐标并对 $y$ 作多项式分解、再取正实边界值得到。因此极点至多一阶，留数非负。在重数不变的区间，$-r_i$ 处的留数是重数乘 $y\partial_y r_i$。重数变化处按序连续延拓即可，沿单坐标变化可先分解无平方因子，除有限个参数外重数局部不变。所有外坐标一起乘 $a$ 时，齐次性给 $r_i$ 同乘 $a$。取 $a=e^{\pm |s|}$ 夹逼即得。根为零的个数由非负系数保证不变。

于是 $p_i(s)(1-p_i(s))=r_i(s)/(1+r_i(s))^2$ 至多是原值的 $e^{|s|}$ 倍。相加得方差比较。先去掉多项式截断，再固定截面，令两自由端趋于无穷。近似阶段的指数矩收敛见[单层荷律](interface.md)，这里同时改变三组正负源强度，仍是在有限图的紧参数集上一致收敛。长柱阶段，改变两个割面的实偏移等于在相邻割面之间插入 $e^{aQ}P e^{b_1Q}$。该算子对复参数在紧集上有界且解析，由时间卷积的阶乘尾直接得到，故两侧取首投影给出指数矩及其导数的收敛。这证明 (4)。

## 二维试探向量

记 $\Lambda(t)=\log\mathbb E_0 e^{tq}$。单割面的 Bernoulli 和表示说明
$$
 e^{-|t|}V\le\Lambda''(t)\le e^{|t|}V,\qquad
 \left|\frac{\mathbb E_0 e^{(t+\mathrm i u)q}}{\mathbb E_0 e^{t q}}\right|
 \le \exp(-2\Lambda''(t)\sin^2(u/2)).
$$
第一式逐因子看实倾斜后赔率乘 $e^t$ 即知，第二式逐因子取模。以上述 $\mathbb E_s$ 下的 $d$ 代替 $q$ 时，也有同样的实倾斜方差界。故对 $|s|\le1$，用均值零及 (4) 得
$$
 \log\mathbb E_s\cosh(s d)\le C s^2 S .                               \tag{5}
$$
这是把对数矩母函数的二阶导上界积分两次，分别取正负 $s$ 而得。

取 $0\le s,t\le1/2$，以
$$
 f_{s,t}=e^{(s+\mathrm i t)Q-\Lambda(2s)/2}b
$$
为单位向量。由两割面的交换对称，
$$
 \langle f_{s,t},(1-P)f_{s,t}\rangle
 =1-\frac{\mathbb E_s\cos(td)}{\mathbb E_s\cosh(sd)}
 \le C(s^2+t^2)S .                                                   \tag{6}
$$
上界用 $1-1/x\le\log x$（$x\ge1$）、(5) 和 $1-\cos(td)\le t^2 d^2/2$。另一方面
$$
 |\langle f_{s,t},f_{s',t'}\rangle|
 \le \exp[-cV((s-s')^2+(t-t')^2)] .                                  \tag{7}
$$
其中实参数项来自 $\Lambda(s+s')-\tfrac12(\Lambda(2s)+\Lambda(2s'))$ 的强凸性估计，虚参数项来自在 $s+s'$ 处倾斜后的特征函数界。

取固定足够大的 $B_0$，在正方网格 $(s,t)=(i,j)B_0/\sqrt V$ 中，$0\le i,j<\lceil\sqrt{2k}\rceil$，任选 $2k$ 点。对 $k\le c_0 V$ 且 $c_0$ 足够小，满足上述参数限制。由 (7) 每行非对角元模之和至多为
$\sum_{a\in\mathbb Z^2\setminus\{0\}} e^{-cB_0^2|a|^2}<1/2$，故 Gram 矩阵至少为单位阵的一半。各向量的 (6) 至多为 $C k S/V$。将列向量右乘 Gram 矩阵的负半次幂得到正交归一族，二次型总和至多增大一倍。由极小极大原理，
$$
 k g_k\le\sum_{i=0}^{2k-1}g_i\le C k^2 S/V .
$$
这给 (1) 首行。与 (2) 相乘给第二行，$k>c_0 V$ 时直接用 $J'g_1\le2V$ 及截顶即可。

## 临界代入

由[平均荷 (1)](mean.md)及其证明，在 $v(I)\subset[a/R,b_*/R]$ 上有 $S\le C\epsilon T/R=:S_*$，且 $dp=J'\,dv$。由[整幂扰动 (1)](resonance.md)，$m_1\le C/R+C\epsilon T/R\le C'$，因而 $g_1\ge c m_1$。同样 $S_*$ 一致有界，故 $\min(g_k,S_*)\ge c\min(m_k,\epsilon T/R)$。对 (1) 第二行在 $v(I)$ 上积分，乘 $R^2/|I|$ 得 (3)。

现在 $hM(h)=R^{-3}$，单调性给 $T^{-1}\le\epsilon\le T^{-1/2}$。因 $\int_I dp/J'\le b_*/R$，除去长度至多 $\eta|I|$ 后有 $J'\ge c\eta RT$。若 $Rm_1\ge\delta\sqrt\epsilon$，由 (2) 有 $V\ge c\delta\eta T\sqrt\epsilon\ge c\delta\eta/\sqrt\epsilon$。故 $1\le k\le c_{\eta,\delta}/\sqrt\epsilon$ 时，(1) 首行给
$$
 g_k\le C_{\eta,\delta}\,k\sqrt\epsilon/R .
$$
减小 $c_{\eta,\delta}$ 使上界至多为 $1/(2R)$，便有 $m_k\le2g_k\le1/R$，完成同时估计。

有限截面部分没有用到临界性。对原问题仍需排除异常小的首隙，或在其余荷上限制同一能量窗内的激发重数。这里的结论没有给出那样的上界。
