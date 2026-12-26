# 整列的谐波检验与三轮扫描接合

**研究推导，待复核。** 三维最近邻单位球面铁磁，固定 $N\ge4$、$\beta>0$ 且 $m_*(\beta)=0$。用[固定乘积的易平面路径](../center/sequence.md)的 $M,A,P$。下文给出
$$
 \boxed{\qquad Q>642/31\quad\Longrightarrow\quad
     A(h)\le C_Q (hM(h))^{4/Q},\qquad
     P(s,0)-P(0,0)-2s/N\le C_Q s^{Q/(Q-4)}
                        \qquad(0<h,s\le1).
       \qquad}                                                      \tag{1}
$$
对照该文的 $104/5$。接合处，一侧是低磁化端点的对角费用，另一侧是第二轮的交叉费用。平面数门槛降至 $321/62$，尚未低于五。

仍在偶周期立方图上取 $hX+s(X^2+W^2)$，记 $Y$ 为额外一轴，$B=(hM/V)\operatorname{Var}\sum_iY_i^2$。只需证明[有限图目标 (2)](../center/sequence.md#有限图的目标)，即固定 $c>0$，对充分小的 $u$，在
$$
        c u^2\le M\le2u,\quad c u^4\le A\le2u^4,\quad
        u^{50}\le h,\quad hM\le2u^Q,\quad s\le u^{Q-4}
$$
时有 $B\le C u^{8+\gamma}+o_V(1)$。这里 $\gamma>0$ 只依赖 $Q$。写 $M\asymp u^a$，$a$ 取在 $[1,2]$ 上。固定
$$
     0<\Delta=Q-642/31<1/1000,\qquad
                   a_0=49/31.
$$
有 $14 a_0+40=3\cdot642/31$。以下幂次计算允许任意小的固定幂损失及 $o_V(1)$，均在各个严格不等式确定之后选取。由[在二次谐波接近目标时积分](../center/sequence.md#只在二次谐波接近目标时积分)，这个有限图目标直接给出 (1)，压强积分的对数仍用略小的 $Q$ 吸收。各向同性正场的起点只要求 $M(h)=o((hM(h))^{1/Q})$，由[已知的正场幂 (7)](../center/defer.md#各向同性正场的推论)足够。

## 大磁化段

当 $1\le a\le 13/10$，由 $h/M\le C u^{Q-2a}$ 直接用[整列估计 (1)](../center/pair.md)，把 $u^{40}$ 换为 $u^{50}$ 只改固定对数幂的常数。以下假设 $13/10\le a\le a_0$。取
$$
  \tau=\Delta/10,\quad \ell=\log(2/h),\quad
  t=M u^{8+\tau},\quad p=h/t,\quad
  x_0=u^L,\qquad L=5a+16-Q+2\tau .
$$
于是 $p\le C u^{Q-8-2a-\tau}$，$x_0\ll M$，$t\ell\ll x_0^3$。最后一个不等式的幂差是 $3Q-14a-40-5\tau\ge3\Delta-5\tau$。

### 原估计中沿用的项

用固定噪声的稀疏高斯记录和[整列估计 (4)、(5)](../center/pair.md#一次谱分离)的全部记号，$v_0=M^2\ell^{-4}$、$r=M^2\ell^{-8}$，有 $r\ge\sqrt p$。删去 $x=m_i<x_0$ 的行、$y=m_j<x_0^3$ 的列及两次抽样上尾，支付对角项并去掉 $K_{ij}>C_1\sqrt{v_iv_j}$ 的项。这里照该文办理，费用如下，忽略固定对数幂及 $O(h^5)$。
$$
 \begin{array}{c|c}
        \text{费用}&\text{幂次下界}\\\hline
          x_0 p/M^3&8+\tau\\
          t/M&8+\tau\\
          t^{1/3}p/M^3& Q-16/3-14a/3-2\tau/3\\
          hM/(x_0^2v_0r)&3Q-32-14a-4\tau
 \end{array}
$$
由 $a\le a_0$，全部条件都有余量。

在 $x,y\in[M/2,3M/2]$ 且 $K_{ij}\le M^2/16$ 处，用[正常端点 (5)](../center/sensitive.md#正常端点上去掉一次粗界)。因该文 (1) 给 $B_*=\mathbb E A_i^2\le C u^{(Q-8-\tau)/2}+o_V(1)$，其第二项 $\sqrt p(B_*M^2A)^{1/4}$ 的幂至少 $5(Q-8-\tau)/8+1-a/2>8$。其余项用 $h/(M\sqrt p)=t\sqrt p/M$、$M^2(\sqrt{tMA}+tM)$，均有固定余量。

### 改动整列检验

如[同一列上的两个检验](../center/pair.md#同一列上的两个检验)，固定 $j$，把第一端按 $x\asymp z,\sqrt{v_i}=w$ 分档，记 $w'=\sqrt{v_j}$。有 $K_{ij}\le C w w'$。将该文 (6) 改成
$$
             H_{ij}\le C\ell^C y (z+w)^{1+\theta},
                     \qquad \theta=1/10.                            \tag{2}
$$
每列每档的例外数至多为 $C\ell^C/[r^2(z+w)^{2+2\theta}]$。为证这一点，令 $n$ 为这些例外点数，用其指示表代入[二次谐波的整列检验 (1)](../center/harmonic.md#结论)的对数版。按[平方核的求和](../center/harmonic.md#第一端点的例外数)，有
$$
        \sum_{\rm 例外} H_{ij}
                  \le C\ell^3 y\big[n(z+w)^2+\sqrt n/r\big].
$$
因为 $z+w$ 有界，取 (2) 的常数充分大即得。在 $x\in[M/2,3M/2],v_i=v_0$ 时也保留原文 (7) 的检验，例外数不超过同一上界。

仍用原文 (5) 中
$$
      M R^*_{ij}\le C M\min\{K_{ij}/x^2,K_{ij}^2/(xy)\}.
$$
在 $y<M/2$ 的列，用第一项。按列数例外，再用 $K_{ij}\le C w w'$，$w\ge M/\ell^2$ 及
$V^{-1}\sum_j\mathbb E[w'\mathbf1_{\{y<M/2\}}]\le C\ell^C p/M^3+o_V(1)$，总费用为
$$
               C\ell^C hp/(r^2 x_0^2 M^{3+2\theta})+o_V(1).
$$
在 $y\ge M/2$ 的列用第二项，$V^{-1}\sum_j\mathbb E (w')^2\le C\ell^C M^2+o_V(1)$，给出
$$
               C\ell^C h M^{2-2\theta}/(r^2 x_0)+o_V(1).
$$
这里已把 $h$ 乘在每列费用里。按 $a\le49/31$，两者幂次下界分别为
$4Q-40-(20+2\theta)a-5\tau$、$2Q-16-(8+2\theta)a-2\tau$，均大于十。

由[抽样上尾](../anisotropy/modulus.md#两个抽样上尾)，可将 (2) 换为 $H^*_{ij}$ 的同一估计。给出额外 $tK_{ij}\ell$ 项的细节。在 $y\ge t u^{-1/2}$ 时，$tK_{ij}\ell\le C y u^{1/2}w\ell$，因 $w\ge M/\ell^2$ 可并入 (2)。在其余列中若此项占优，则用 $M_{ij}^{a_{ij}}\ge t H^*_{ij}$ 得 $M R^*_{ij}\le C M K_{ij}\ell$。由 $h\sum_i K_{ij}=y$，总付 $C M t u^{-1/2}\ell$，幂次足够。抽样上尾本身的可积余项同原证明。

### 改动后的两批

若 $x\notin[M/2,3M/2]$ 或 $v_i>v_0$，用[整列估计 (5)](../center/pair.md#第一端点的下限及谱余项)的第三项、行和及新的 (2)，整行只付 $C\ell^C M x(x+w)^{1+\theta}$。按[后验尾和谱档](../center/pair.md#合计)，这些异常行上 $x^{2+\theta}+w^{2+\theta}$ 的均值至多 $C\ell^C p/M^{2-\theta}+o_V(1)$。确实对 $x$ 用 $C p\ell/l^4$ 的上尾积分，对 $w>\sqrt{v_0}$ 用第四次矩界，其余乘异常概率。故总付 $C\ell^C p/M^{1-\theta}+o_V(1)$，幂次 $Q-8-(3-\theta)a-\tau>8$。

余下第一端正常，且 $v_i=v_0$。同原证明，剩余的列必须满足 $|y-M|>M/2$ 或 $w'\ge c' M$，且
$$
      M_{ij}^{a_{ij}}\ge c'\frac{M^2y^2}{M y+K_{ij}},
         \qquad H^*_{ij}\le C\ell^C M\min\{K_{ij},M^\theta y\}.
$$
于是
$$
      M R^*_{ij}\le C\ell^C
       \begin{cases}
            M K_{ij}\min\{M^{2\theta}, K_{ij}^2/y^2\},&K_{ij}\ge M y,\\
            M^{2+\theta} K_{ij},&K_{ij}<M y .
       \end{cases}
$$
在第一项中对最小值取几何平均，再代入 $K_{ij}\le C M w'$；用列和 $h\sum_i K_{ij}=y$，两种情形合计每列至多付 $C\ell^C M^{2+\theta}(w'+y)$。异常列上 $w'+y$ 的平均至多 $C\ell^C p/M^3+o_V(1)$，故仍只付 $C\ell^C p/M^{1-\theta}+o_V(1)$，完成大磁化段。

## 小磁化段

取 $a_0\le a\le2$。以下用[多轮顺序估计 (3)、(4)、(5)](../center/sequence.md#正常点随即作出决定)中的 $x,A_i,Z_i$。每轮在到达点 $i$ 时只读已有的精确 $Y$ 及过去的随机数。成功概率为 $p_j=u^{b_j}$。记 $D_j$ 为进入第 $j$ 轮的点所占比例的期望上界，允许乘任意小的负幂并加 $o_V(1)$，信息量按 $v=\sum_{j\ {\rm 已到达}}p_j\sqrt{D_j}$ 计费。

为核算幂次，先令
$$
       q=642/31,\quad
       d_A=q-28+14a/3,\qquad d=q-8-6a+3d_A/2=55/31+a .
$$
当 $a=a_0$，$d_A=8/93>0$，且
$$
       2a+(4a+d)/2=8.
$$
最后一式在 $a>a_0$ 时改成严格大于。使用如下三轮。
$$
\begin{array}{c|c|c|c}
    j & b_j & D_j & \text{在本轮作决定的条件}\\\hline
    0 & q-12+2a+\Delta/2 & 1 & A_i\ge c u^4/2\\
    1 & q-8+d_A-2a+\Delta/2 & u^{d_A} & x\ge u^{a+\tau}\\
    2 & 4a+d/2+\Delta/2 & u^d & x\ge u^L
\end{array}
\qquad L=(q-8-4a)/2+d/4 .
$$
这里 $L$ 只用于小磁化段。

第一轮留下比例由[下尾 (4)](detail.md#扫描前的下尾)给出。在 $b=q-12+2a$ 时，该式三项减去 $d_A$ 依次为
$$
             q/2-14+7a/3,\qquad 0,\qquad 8/3-4a/3 .
$$
均非负。使用实际的 $b_0$ 后还有 $\Delta/2$ 余量。因 $b_0\ge4a$，由普通探针误差及条件 Jensen 得 $\mathbb E_\circ x^2\le C M^2+o_V(1)$。故[顺序估计 (3)](../center/sequence.md#正常点随即作出决定)中的首项本轮至多付 $C u^{Q-b_0+2a-4}+o_V(1)$，幂为 $8+\Delta/2$。

第二轮结束时信息量的幂至少为 $4a+d+\Delta/2$。确实 $b_1+d_A/2$ 等于此数，且 $b_0$ 比它多 $q-12-55/31-3a\ge0$。因此[预测下尾 (4)](../center/sequence.md#各阶段的信息预算)在 $x<M/2$ 处给出第三轮的 $D_2$。第三轮仍有同一信息量的幂。各轮所用的 $b_j$ 都大于相应进入比例幂的一半，故 $\max p_j\le C\sqrt v$。后两轮在 $A_i\ge x^4$ 下，顺序估计首项的幂依次为
$$
        Q-b_1+d_A-2a-2\tau=8+\Delta/2-2\tau,\qquad
        Q-b_2+d-2L=8+\Delta/2 .
$$

各轮交叉项用[多轮估计 (5)](../center/sequence.md#各阶段的信息预算)。幂次下界为
$$
       \min\big\{
        2a+(4a+d+\Delta/2)/2,\quad
        2a+(Q-4)/2,\quad
        a+11(4a+d+\Delta/2)/16\big\}>8 .
$$
第三轮之后全部实际读取，终结费用的幂至少为
$$
            a+d+L=(q-8)/2-a+5d/4>8 .
$$
故得到所需的有限图估计。这里已在两段保留正余量，可以将信息损失取得充分小。
