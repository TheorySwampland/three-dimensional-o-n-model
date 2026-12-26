# 共形只需四次桥平均略高于一阶

**条件判据，待复核。** 三维零场自由 XY 在 $\beta_\chi$。假设非零全格距极限 W、标准柱曲率界 H 和[单盒检验 (P)](../entropy/grid.md)。把[三扇区](../hodge/cycle.md)接到[真实布朗桥](../exit/bridge.md)，只检验给定两端后的一枚四次外幂。次数三的传播无须有格盒半径的多项式界。这里没有证明所需的四次矩阵估计。

## 判据

取[固定频带](../hodge/fixed.md#窗的选择)的坐标，$L\ge2$，$n=2(2L+1)^3$，$a\in[L^{-1/12},L^B]$，$B>0$ 固定。写 $X_i=a\Phi(e_i^L)$，用独立标准布朗运动 $B_t$，记
$$
   Y_t=tX+B_t,\quad \mu_t=\mathcal L(Y_t),\quad
   m_t=\mathbb E[X\mid Y_t],\quad C_t=\operatorname{Cov}(X\mid Y_t),
   \qquad 0\le t\le1 .
$$
时间 $s$ 到 $t$ 保持创新不动的初值微分及四次拉回桥平均为
$$
  \partial_t J_{s,t}=C_t J_{s,t},\qquad J_{s,s}=I,\qquad
  K(s,x,y)=\mathbb E\!\left[
       \left(\bigwedge\nolimits^4 J_{s,1}\right)^*
                             \,\middle|\,Y_s=x,Y_1=y\right].
$$

若有常数 $r>1,A<\infty$，在无穷多个 $L$ 各可取一枚 $a$ 使
$$
 \boxed{\qquad
     \int_0^1 \frac{s^3}{\sqrt{1-s}}\,
           \left\|\,\|K(s,Y_s,Y_1)\|_{\rm op}\,\right\|_r ds
                       \le L^A ,
 \qquad}                                                          \tag{1}
$$
则全部分离磁核共形。还可把被积的矩阵范数换成
$$
   \left\|T_s^{(4)}:L^p(\mu_1)\longrightarrow L^u(\mu_s)\right\|,
   \qquad
   T_s^{(4)}\beta(x)=
       \mathbb E[K(s,x,Y_1)\beta(Y_1)\mid Y_s=x]
$$
在**光滑准确四形式**上的范数，对任意一对固定 $1<u<p<\infty$ 即足够。这里和下文的形式均用正交外积基的欧氏范数。矩阵版本推出后一版本，取 $1/u=1/r+1/p<1$ 用条件 Jensen 与 Hölder 即可。

## 只保留一个次数

反设不共形。记 $\mathcal B$ 为[固定频带的三次平移泛函](../hodge/fixed.md#只把三形式拉回)。对每个固定 $v>1$ 和任意三形式 $\eta$，
$$
          \|\mathcal B(\eta)\|\le C_v L^{C_B}\|\eta\|_{v,\mu_1},
          \qquad \mathcal B(d\chi)=0 \quad(\chi\in C_c^\infty).
                                                                    \tag{2}
$$
这是[弱矩界 (2)](../hodge/band.md#两端都用弱矩)取 $1<v'<v$，给三次平移速度的积留出 $1/v'-1/v$ 的矩预算。速度的全部固定阶矩只付多项式，因窗频率有界、$a\le L^B$、表长多项式，见固定频带文的 (4)–(5)。输出在固定有限维空间。

由同文 (2)–(5)，对任给 $D$，所有充分大 $L$ 上有光滑三形式 $\Omega$ 满足
$$
  \|\mathcal B(\Omega)\|\ge c,\qquad
          \|d\Omega\|_{2,\mu_1}\le L^{-D},\qquad
          \|\Omega\|_\infty+\|d\Omega\|_\infty\le C_D L^{C_B}.        \tag{3}
$$
上确界来自[撤除输入截断](../hodge/fixed.md#选一张有信号的局部表)后保留的真实函数及其固定阶导数的逐数据上界，拉回的线性映射范数小于一。幂次与 $D$ 无关。可先将 $\Omega$ 乘大球截断，保持三式至固定倍。于是任给固定 $p<\infty$，靠增大 $D$，$\|d\Omega\|_{p,\mu_1}$ 可压到任意指定负幂。

在这个固定 $L$ 上使用[桥公式 (3)–(4)](../exit/bridge.md#回到同一观测)，写
$$
     \Omega=d H_3\Omega+H_4 d\Omega,\quad
     H_4\beta(y)=\int_0^1s^3\mathbb E\left[
          \iota_{(y-Y_s)/(1-s)-m_s}\ T_s^{(4)}\beta(Y_s)
                                      \,\middle|\,Y_1=y\right]ds .
$$
这里的 $T_s^{(4)}$ 是给定当前点后**另求**终点拉回的条件平均，外面的收缩向量使用原终点。由[无界信号的桥公式](../isolation/third.md#信号无界时直接使用真实路径)，对这次恒等式的合法性只要在固定表上有全部固定阶雅可比矩，不要求其大小随 $L$ 受控。具体地，固定 $L$ 有
$\mathbb E\exp(c|X|^2)<\infty$ 对所有 $c>0$，见[频带报告](../hodge/fixed.md#原格上极限)。若
$h_t(x)=\mathbb E\exp(x\cdot X-t|X|^2/2)$，则 $h_t\ge e^{-\mathbb E|X|^2/2}$。在 $|X|\ge\epsilon |x|$ 上用 $x\cdot X\le\epsilon^{-1}|X|^2$，从而
$$
     \|C_t(x)\|\le \mathbb E[|X|^2\mid Y_t=x]
                            \le\epsilon^2|x|^2+C_{\epsilon,L}.
$$
$\sup_{t\le1}|Y_t|$ 有某个正阶的平方指数矩。故 $\exp(\int_0^1\|C_t\|dt)$ 有全部固定矩，所引公式可用，$d H_3\Omega$ 还可在 $L^v$ 中以紧支光滑准确形式逼近。因此 (2) 消去整项 $d H_3\Omega$。

取 $1<v<u$，$1/w=1/v-1/u$。收缩向量等于 $X-m_s+(B_1-B_s)/(1-s)$，在联合律的 $w$ 阶范数至多 $C_w L^{C_B}(1-s)^{-1/2}$。由 (2)、条件 Jensen 和 Hölder，
$$
 \begin{aligned}
     c
       &\le \|\mathcal B(H_4 d\Omega)\|\\
       &\le C_v L^{C_B}\int_0^1\frac{s^3}{\sqrt{1-s}}
                          \|T_s^{(4)}d\Omega\|_{u,\mu_s}\,ds .
 \end{aligned}                                                     \tag{4}
$$
代入假设与 (3) 得矛盾。这也说明只需对 (3) 的特定 $d\Omega$ 控制 (4)。次数四允许先按双端条件平均，积分只用一个固定的 $r>1$，可离一任意近。

## 不平均桥的充分版本

逐样本 $J_{s,t}$ 的各奇异值至少一，因为 $|J_{s,t}v|^2$ 对每一 $v$ 不减。因此 $\|\bigwedge^4 J_{s,1}\|\le\|\bigwedge^4 J_{0,1}\|$。若对某一固定 $\epsilon>0$ 有
$$
              \mathbb E\left\|\bigwedge\nolimits^4 J_{0,1}
                                 \right\|^{1+\epsilon}
                                      \le L^A,                     \tag{5}
$$
则由 Jensen 取得 (1)。这里的 (5) 比 (1) 强，一阶矩本身没有足够的 Hölder 余量。
