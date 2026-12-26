# 和差核是真正非负的内积

**研究定理，推导待复核。** 固定[原 GG 环面](../lattice/maxwell.md#有限环面和方向)。取两份逐站质量 $t_1(x)\ge t_0(x)$，增量项在作用中为 $t_j(x)\epsilon^2\rho_x^2/2$，其余参数相同。以 $\mu_{j,q}$ 表净源 $q$ 的真磁通 $X$ 的正测度，除以第 $j$ 份无荷配分。写
$$
       S=X_1+X_0,\qquad D=X_1-X_0 .
$$
原来的[和差正核](duplicate.md#和差核)和[有序质量的版本](pair.md#两个核)中，幂级数展开的各行函数可以变号。这里给出非负分解。

## 同一份辅助概率

存在正测度 $d\omega$ 及每个整数零和表 $p$ 的非负核 $K_p(\omega,du)$，在 $p\equiv r\bmod 2$ 时有
$$
 \boxed{\qquad
     \mathcal L\big(S,D\,;\,
        \mu_{1,(p+r)/2}\otimes\mu_{0,(p-r)/2}\big)
          =\int K_p(\omega,du)K_r(\omega,dv)\,d\omega .
          \qquad}                                                   \tag{1}
$$
左边记未归一的推前。不同奇偶时右边为零。$\omega$ 可以保留**各站的两份无序模长**，(1) 此时对这份额外记录联合成立。还可以保留所有键上和差整数的共同奇偶表。每份原权同乘一个实的磁通二次改权也适用，只需新 Maxwell 型正定。

特别地，令 $p=r$，除以总质量。条件于 $\omega$，$S,D$ 是同分布的独立变量。该解释能用于外单极、真实磁通的全部联合阶及同一热中心下的两份热场之和。不能从 (1) 把**两份各自有标签的**热场也一并读出。

## 每站两枚符号

给定每站两份无序模长，写
$$
         \rho_{1,x}=a_x+\sigma_x d_x,\qquad
         \rho_{0,x}=a_x-\sigma_x d_x,\qquad
            a_x\ge d_x\ge0 .
$$
先验中取公平符号 $\sigma_x$，所有交换对称的径向权并入背景测度。唯一不对称的站项是
$$
          \exp\{-\epsilon^2(t_1(x)-t_0(x))a_x d_x\sigma_x\}.
$$
用独立公平符号 $\zeta_x,\zeta'_x$，取 $\sigma_x=-\zeta_x\zeta'_x$。两组原角换成 $B+C,B-C$ 模 $2\pi$。在还原主值时按[奇偶表换元](duplicate.md#和差核)吸收整数余边界。于是
$$
       S=m+RB/\pi,\qquad D=l+RC/\pi,\qquad
        m\equiv l\bmod2,\quad\partial m=p,\quad\partial l=r .
$$
两份 Maxwell 权已按两列分开。

对每键 $e=xy$ 定义
$$
 f_e(B,\zeta)=\sqrt2\,\big(
       \sqrt{a_xa_y}\cos B_e,\
       \sqrt{d_xd_y}\zeta_x\zeta_y\cos B_e,\
       \sqrt{a_xd_y}\zeta_y\sin B_e,\
       \sqrt{d_xa_y}\zeta_x\sin B_e\big),
$$
对每站定义 $f_x(B,\zeta)=\epsilon\sqrt{(t_1(x)-t_0(x))a_xd_x}\,\zeta_x$。合记为一份向量 $f$。则两份跳跃的交叉指数和全部不对称站项的指数，恰为
$$
                  f(B,\zeta)\cdot f(C,\zeta').
$$
事实上单键的两角相加是
$$
 2(a_xa_y+d_xd_y\sigma_x\sigma_y)\cos B_e\cos C_e
      -2(a_xd_y\sigma_y+d_xa_y\sigma_x)\sin B_e\sin C_e .
$$
第二项的负号被两个符号的乘积吸收，站项同样。用同维标准实高斯 $W$ 和
$$
       L_W(v)=\exp\{W\cdot v-\|v\|^2/2\},\qquad
       E_W L_W(v)L_W(w)=e^{v\cdot w}.
$$
把 $W$、无序模长及逐键共同奇偶表 $\gamma$ 连同全部公共常数并作 $\omega$。行 $p$ 的核为在
$m\equiv\gamma,\ \partial m=p$
上求和，对 $B$ 用 Haar，对 $\zeta$ 用公平符号，以
$$
             L_W(f(B,\zeta))\exp[-\|m+RB/\pi\|^2/(4c)]
$$
作权，读出 $u=m+RB/\pi$。列同式。由非负性直接积分即得 (1)。这里不需要在给定角背景时逐项展开正弦幂，也不要求每站两个真实模长相同。

## 允许不同的真实磁源

置 $G_{j,p}(h)=\int e^{(h,X)}d\mu_{j,p}(X)$，$h$ 为实边表。在 $K_p$ 上乘 $e^{(h,u)/2}$ 并对 $u$ 积分，所得非负函数记为 $L_{p,h}(\omega)$。给 $\omega$ 的概率 $P_{p,h}$ 取密度
$$
                    L_{p,h}^2/G_{1,p}(h) .
$$
对同奇偶的 $p,r$，两份概率的 Hellinger 亲和系数为
$$
 \boxed{\quad
    \int\sqrt{dP_{p,h}\,dP_{r,k}}
     =\frac{G_{1,(p+r)/2}((h+k)/2)\,
             G_{0,(p-r)/2}((h-k)/2)}
              {\sqrt{G_{1,p}(h)G_{1,r}(k)}} .
           \quad}                                                  \tag{2}
$$
这是 (1) 对正指数的直接积分，行函数的非负性不可少。$P_{p,h}$ 的无序半径边缘就是第一份用 $p,h$、第二份用无荷零源时，独立抽样后逐站遗忘标签。两份都零荷，$k=-h$ 时，(2) 正好为两质量的恒源配分增量之比。因而对[物理恒源压强](../convex/constant.md#结论)，$t_1\ge t_0$ 任意，$h$ 是常一形式 $H$ 的逐边积分，有
$$
      \lim_N\lim_{\rm vol}
       -\frac1{\text{物理体积}}\log\int\sqrt{dP_{0,h}\,dP_{0,-h}}
                           =G(t_1,H)-G(t_0,H).
                                                                    \tag{3}
$$
此时两份无序模长边缘精确相等。因此若对 $t_0$ 已有一个正半宽，(3) 右边在该球内就只剩 $G(t_1,H)$。

## 向连续真空传递的条件独立

取 $p=r$，可读任意一份固定的实磁源 $h$，两份分别抽 $p,h$ 与无荷零源。取有限组磁通窗，允许另外保留两份热场之和。在有[联合律收敛](../current/unique.md#结论)的列上，$S,D$ 的连续读数仍能在同一随机概率 $P$ 下条件独立同分布。确实每层条件概率由上一节的行核归一得到，其重心即 $S$ 的边缘。重心紧性给这些随机概率的分布紧性。具体对每个 $k$ 选紧集 $C_k$，使重心在外面小于 $\eta 2^{-2k}$，则除去至多 $O(\eta)$ 的概率，条件概率在每个 $C_k$ 外均至多 $2^{-k}$。与热场之和一起取极限，先对磁通的有界连续乘积测试即得 (1) 对角的条件独立叙述。可数多窗用乘积空间同理，或取可分的局部分布实现。这里未断言辅助高斯表和整数奇偶表各自有连续极限。

一个方便的读法是记 $M$ 为随机概率的均值。两边二阶矩存在时，由条件独立即有
$$
         \operatorname{Cov}(M)=
                 \operatorname{Cov}_{1,p,h} X-\operatorname{Cov}_{0,0}X .
$$
在给定热场和之后，也有相同的协方差差公式，右侧此时须用两份原概率在该条件下的边缘协方差。事实上给定无序记录后 $S,D$ 仍同分布，故第二份磁通条件均值为零，两份磁通的交叉协方差对称部分由代数相消。各个 $p$ 分别取极限就能得到这一结论，不必先将不同荷表的隐藏变量耦合。
