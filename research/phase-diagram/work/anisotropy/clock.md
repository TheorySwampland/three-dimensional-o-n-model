# 易轴背景下条件圆周的高矩

**研究推导，待复核。** 任意有限图，$N\ge2$。记 $X=s^1,\ Y=s^2,\ \zeta=X+\mathrm iY$。取作用
$$
    \sum_{i<j}\sum_{l=1}^N J_{ij}^l s_i^l s_j^l
          +\sum_i(u_i X_i^2+h_i X_i),\qquad
             J_{ij}^1\ge J_{ij}^l\ge0,\quad u_i,h_i\ge0 .
$$
读数为 $\mu$。假设 $\max_i(u_i+h_i+\sum_j J_{ij}^1)\le B$。下面的条件律取在这一张图上，包括给定的纵场。四分量时另有先取无场表再加纵场的版本。

## 结论

记 $r_i=|\zeta_i|$，给定 $r$ 后写 $\zeta_i=r_i e^{\mathrm i\theta_i}$。以 $\lambda$ 记 $r$ 的律，尖括号加角标 $r$ 记条件圆周上的均值。定义
$$
 \begin{aligned}
   m_i(r)&=\langle\cos\theta_i\rangle_r,\qquad
   G_{ij}(r)=\langle\cos(\theta_i-\theta_j)\rangle_r,\\
   M_i&=\mu X_i,\quad A_i=\mu\zeta_i^2,\qquad
   D_{ij}=\mu(\zeta_i\bar\zeta_j).
 \end{aligned}
$$
所有这些量都实且非负。对任意二的非负整数次幂 $k$，$i\ne j$，有
$$
 \boxed{\begin{aligned}
  \lambda m_i(r)^{k^2}
     &\le C k^{(N-2)/2}\,(M_i+C\sqrt{k A_i})^k ,\\
  \lambda G_{ij}(r)^{k^2}
     &\le C k^{N-2}\left(M_i+M_j+
                  C\sqrt{k(A_i+A_j+2D_{ij})}\right)^{2k}.
 \end{aligned}}                                                     \tag{1}
$$
$C$ 只依赖 $B,N$。左端读的是单位角，不带半径权。第二条亦可用于条件纵向二点 $\langle\cos\theta_i\cos\theta_j\rangle_r$，因为另一套正弦符号为零场铁磁 Ising。

单点易轴为零而纵横耦合相等时，$A_i\le M_i^2$。特别，**普通零场各向同性**时 $A_i=M_i=0$，则
$$
    \lambda G_{ij}(r)^{k^2}\le C k^{N-2}(C k\,\mu(s_i\cdot s_j))^k .
                                                                    \tag{2}
$$
若 $\pi$ 为三维最近邻模型中 $m_*=0$ 时的平移不变参考态，在其平面半径律下几乎必然对每个固定 $\epsilon\in(0,1)$，对充分大 $R$ 有
$$
      \sup_{\substack{i,j\in Q_R\\ |i-j|_\infty\ge R^\epsilon}}
                  G_{ij}(r)\le R^{-c\epsilon^2}                     \tag{3}
$$
其中 $c>0$ 为绝对常数。在 (1) 中正的 $A_i$ 项不能直接略去。这里没有把条件磁化的幂用[多条路都到场的权](open.md)控制，仍然允许外腿在易轴项上消耗。

## 有效的荷矩母函数

对非负实表 $a,b$ 取 $T=\sum_i(a_i\zeta_i+b_i\bar\zeta_i)$。有逐系数比较
$$
             \boxed{\quad
       \mu e^{z T}\ \le_{\rm coeff}\
               \exp\big(z\mu T+z^2\mu(T^2)/2\big).
                    \quad}                                        \tag{4}
$$
事实上取[实锥的稳定多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。在其中代入每个纵场 $h_i+z(a_i+b_i)$ 及横场 $\mathrm i z (a_i-b_i)$。为使场严格进管，先给所有纵场补一个正实常数。逼近多项式关于 $z$ 有实系数，因为各点普通作用保持全体 $Y$ 的共同反号，所引构造保留这一对称，球面逼近在场分量上亦有实系数。取足够靠后的多项式，除以它在零点的值，则可写成
$$
                  \prod_l(1+c_l z+d_l z^2),
                         \qquad c_l,d_l\ge0 .
$$
这只用所有根在闭左半平面，配对共轭复根即可。以同样系数的指数逐项上估，$\sum c_l$ 是一次系数，$\sum d_l$ 至多是二次系数。紧收敛后再撤去补场得到 (4)。

还需保留不同外腿的系数非负。给定 $r$ 后，角作用由
$$
 \frac{r_i r_j}{2}
       \left[(J_{ij}^1+J_{ij}^2)\cos(\theta_i-\theta_j)
                  +(J_{ij}^1-J_{ij}^2)\cos(\theta_i+\theta_j)\right],
       \qquad \frac{u_i r_i^2}{2}\cos(2\theta_i),
       \qquad h_i r_i\cos\theta_i
$$
及无关常数构成，每个余弦系数非负。按角度 Fourier 展开，任何整数荷矩均非负，故 $\zeta_i,\bar\zeta_i$ 的任何单项式的均值都非负。以 (4) 右端作均值 $\mu T$、方差 $\mu(T^2)$ 的真实高斯变量的矩母函数，按绝对矩的三角不等式得到
$$
                 \mu(T^l)\le(\mu T+C\sqrt{l\mu(T^2)})^l .
$$
先取 $T=\zeta_i$。再取 $T=\zeta_i+\bar\zeta_j$ 和 $l=2k$，仅留中间项，即得 (1) 右端幂次对 $\mu \zeta_i^k$ 及 $\mu(\zeta_i^k\bar\zeta_j^k)$ 的上界。等强而无易轴时 $A_i\le M_i^2$ 见[两种荷的次数比较](harmonic.md#改变场强的两个界)，其二阶证明不需场齐次。零场时各向同性直接给 $D_{ij}=(2/N)\mu(s_i\cdot s_j)$。

## 角度的整数线性形式

任意有限批整数线性形式 $b_e\cdot\theta$，$b_e\in\mathbb Z^V$，作用 $\sum_eK_e\cos(b_e\cdot\theta)$，$K_e\ge0$。记 $c(p)$ 为任意 $p\in\mathbb Z^V$ 的角度 Fourier 矩。则
$$
                        c(p)^4\le c(2p).                            \tag{5}
$$
对每个非零系数用[圆周热核混合](../xy/cable.md)的单边 Fourier 公式，将 $I_n(K_e)/I_0(K_e)$ 写为 $u_e^{n^2}$ 的平均，零系数略去。展开以后，给定 $u$ 的流配分为
$$
          Z_p(u)=\sum_{n\in\mathbb Z^E:\ \sum n_e b_e=p}
                                    \prod_e u_e^{n_e^2}.
$$
按 $Z_0(u)$ 重权后平均 $Z_p(u)/Z_0(u)$ 就得到 $c(p)$。各项非负，可由原有限图上的 Fourier 绝对收敛逐项积分。[奇偶平方](../xy/quarter.md#一张时间表中的四次方)只用约束的线性性。具体地按 $n$ 逐边的模二余数 $s$，记 $A_d(s)$ 为上式加约束 $n\bmod 2=s$ 后把权换为 $\prod u_e^{n_e^2/2}$ 的和。两份流的和与差可以反解的条件就是逐边同奇偶，故
$$
 \begin{aligned}
     Z_p^2&=\sum_s A_{2p}(s)A_0(s),\\
     Z_{2p} Z_0&=\sum_s A_{2p}(s)^2,\qquad
                  Z_0^2=\sum_s A_0(s)^2 .
 \end{aligned}
$$
Cauchy 再按 $u$ 取平均用 Jensen 即得 (5)。重复此式给 $c(p)^{k^2}\le c(kp)$。

## 去掉局部半径

给定 $r$ 的上述角图上，用 (5) 于 $p=e_i$ 或 $e_i-e_j$。所得右端 $c(kp)$ 随每个半径不减，由[两角展开](replica.md#逐点展开)所用的圆周 Ginibre 直接对每一个余弦作用求导即可。给定其它所有半径，$\{i,j\}$ 上的条件半径律与两点独立先验的密度比介于只依赖 $B$ 的正数之间，只需暂时去掉接触两点的全部作用。由独立律的正关联，对 $p=e_i-e_j$ 有
$$
       \lambda [(r_i r_j)^k c(kp)]
              \ge c_B\left(\int r^k\,d\rho_N(r)\right)^2
                                \lambda c(kp),
$$
其中 $\rho_N$ 是单点先验半径律。单点版本只用一份半径。$N>2$ 时 $r^2$ 服从 $\operatorname{Beta}(1,(N-2)/2)$，故积分至少为 $c_N k^{-(N-2)/2}$。$N=2$ 时半径为一。代入 (4) 的后果即证 (1)。

## 零场无限体积

取偶环面趋于 $\pi$。对固定有限窗口中的有界连续半径测试 $H$，条件期望的对偶式
$$
 \|G_{ij}(r)\|_q
     =\sup_{\|H\|_{q'}\le1}\left|\pi[H(r)\cos(\theta_i-\theta_j)]\right|,
          \qquad q>1
$$
中的上确界可限于上述窗口测试，再放开窗口。这里 $q'$ 是共轭指数，角度函数只在半径为零处有不连续，而该事件为零测。由环面 Hölder 界取极限得 (2) 在 $\pi$ 下仍成立。条件二点非负也可由同一测试传递。若 $\pi$ 下只看给定 $r$ 的自由圆周二点，它不超过实际条件二点，这由任一固定盒内的删边比较先在环面应用，再积分窗口测试即可。

[红外点值界](../../../ising-to-o-n/work/continuity/maximal.md)给 $\pi(s_i\cdot s_j)\le C/(1+|i-j|_\infty)$。在二进 $R$ 上取 $k$ 为不小于 $24/\epsilon$ 的最小二次幂。对距离至少 $R^\epsilon/2$ 的任一对点，由 (2) 有
$$
     \Pr\{G_{ij}(r)>R^{-\epsilon/(2k)}\}
                               \le C_{k,N,B} R^{-k\epsilon/2}.
$$
对至多 $C R^6$ 对位置取并并用 Borel–Cantelli，稍减常数即得全列 (3)。同时对可数个有理数 $\epsilon$ 取交后也可取每个实数 $\epsilon$。

最后在四分量时，若按[无场表的两个圆周](../disorder/four.md)取第一平面的半径，再在第一平面加非负纵场，得到的条件读数 $m_i(r),G_{ij}(r)$ 也满足 (1)，右端取加场后的真实 $\mu$。事实上加场后两半径律之间的密度比随表增加，由圆周正关联及给定半径后的场积分得到，无场表有 FKG 格条件。于是对这两个非负递增读数，可从无场表改用真场表作上界。此末步要求第二平面也是允许的铁磁圆周，普通纵横键强的次序在该平面两轴间可以共同对换。
