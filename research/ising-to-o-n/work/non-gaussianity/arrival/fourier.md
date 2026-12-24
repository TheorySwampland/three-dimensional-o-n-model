# 给定角电荷以后两枚磁端的同点概率

**研究推导，待复核。** [磁极点的张量恢复](polemode.md)可在逐点角电荷上给出一个带条件的结论。按角配分的正 Fourier 系数抽取一份电荷表，再在这张表内读取有编号的磁端位置。给定所有平面外真实坐标、磁端数和电荷表后，任意两个不同编号落在同一格点的条件概率，除以确定的尺度后仍要集中到常数。这是同一份系数内的两个磁端，和给定同一电荷表再独立抽两次端点有很不相同的读数。尚未由此得到矛盾。

## 有限图的系数

取有限零场铁磁单位球面图 $J$，整数 $N\ge3$。固定非负权 $\ell$，$0<\delta<1,\ \tau=1-\delta$。在包括对角常数的增边图 $J'=J+\tau\ell\ell^{\mathsf T}$ 上，写
$$
        z_i=x_i^1+\mathrm i x_i^2=r_i e^{\mathrm i\theta_i},
        \quad y_i=(x_i^3,\ldots,x_i^N),\qquad
                      r_i=\sqrt{1-|y_i|^2} .
$$
未加作用时 $y_i$ 的独立边缘记为 $d\lambda$，给定 $y$ 后各角独立均匀。以下用
$$
    d\nu(y)=
       \exp\left(\sum_{i<j}J_{ij}y_i\cdot y_j+
                \tfrac12\tau\left|\sum_i\ell_i y_i\right|^2\right)
                                  d\lambda(y).
$$

取任意 $P_{ij}\ge0$ 满足 $P_{ij}+P_{ji}=J_{ij}/2$，$P_{ii}=0$。这个分配可以依赖于 $y$。置
$$
 \begin{aligned}
       b_i&=\sqrt{\tau/2}\,\ell_i r_i,\qquad w_i=e^{\mathrm i\theta_i},
               \qquad L=\sum_i b_i w_i,\\
       \Psi_m(w)&=\frac{L^m}{\sqrt{m!}}
                     \exp\left(\sum_{ij}P_{ij}r_i r_j w_i w_j^{-1}\right)
                    =\sum_n c_m(n) w^n,\qquad m\ge0.
 \end{aligned}
$$
因各系数非负，$c_m(n)\ge0$。这里 $n$ 为全体顶点上的整数表，$\sum_i n_i=m$。固定图上这些 Fourier 级数绝对收敛。令 $Z'$ 为增边图总配分。由于
$$
       \sum_m|\Psi_m|^2
              = \exp\left(\tfrac12\tau |z_\ell|^2+
                    \sum_{i<j}J_{ij}\operatorname{Re}(z_i\bar z_j)\right),
$$
Parseval 给出概率
$$
                      d\mathbb P(y,m,n)=\frac{c_m(n)^2}{Z'}\,d\nu(y).
                                                                    \tag{1}
$$
省略 $m,n$ 后是增边图的真实 $y$ 边缘。只省略 $n$ 时，等价于在增边图抽真实自旋，再取均值为 $|L|^2$ 的 Poisson 整数 $m$。不必在给定自旋时另抽 $n$。

给定 $y,m,n$，按 $c_m(n)$ 中各项的非负权归一抽取一项，$L^m$ 中的 $m$ 个位置都保留编号。写 $k_i$ 为其中落在 $i$ 点的编号数。此时
$$
 \begin{aligned}
      n_i&=k_i+\sum_j(a_{ij}-a_{ji}),\\
      p_i&=\frac{\mathbb E[k_i\mid y,m,n]}m
             = \frac{b_i c_{m-1}(n-e_i)}{\sqrt m\, c_m(n)},\\
      d_i&=\frac{\mathbb E[k_i(k_i-1)\mid y,m,n]}{m(m-1)}
             =\frac{b_i^2 c_{m-2}(n-2e_i)}
                            {\sqrt{m(m-1)}\,c_m(n)} .
 \end{aligned}                                                       \tag{2}
$$
这里 $a_{ij}$ 为指数展开中 $i\to j$ 的边次数。$p_i$ 是一个编号的位置概率，$d_i$ 是两个不同编号都在该点的概率。各式在 $m$ 足够时使用，不够时置零。$c_m(n)=0$ 的表不抽取。

给定一张边割，将所有跨割边都选择从一侧 $S$ 指向另一侧，则 $\sum_{i\in S}n_i$ 恰为落在 $S$ 中的编号数加跨割边副本总数。另在二部图上，若全部边从第一部指向第二部，且 $\ell$ 支于第一部，则固定第二部的电荷后，第一部的系数由多项式
$$
        \frac{L^m}{\sqrt{m!}}
           \prod_{j\text{ 在第二部}}
             \frac{\left(\sum_i P_{ij}r_i r_j w_i\right)^{-n_j}}
                        {(-n_j)!}
$$
给出，全部 $n_j\le0$。这两个读法只需 (2) 首行。

## 两种抽法的二次矩

记 $(m)_{\downarrow j}=m(m-1)\cdots(m-j+1)$，$p_{i,j}$ 表 $j$ 个指定不同编号都落在 $i$ 的条件概率。任意非负可测函数 $F$ 满足
$$
 \boxed{\qquad
   \mathbb E_{\mathbb P}\big[(m)_{\downarrow j}p_{i,j}^2
                                  F(y,m-j,n-j e_i)\big]
          =\mathbb E_{\mathbb P}\big[b_i^{2j} F(y,m,n)\big].
       \qquad}                                                       \tag{3}
$$
确实重复 (2) 并将平方代入 (1)，只余 $b_i^{2j} c_{m-j}(n-j e_i)^2$。当它严格正时 $c_m(n)$ 必正，因可将删下的所有编号放回。由旋转对称，$r_i^2$ 的无条件边缘为 $\operatorname{Beta}(1,(N-2)/2)$。特别写 $(a)_{\uparrow j}=a(a+1)\cdots(a+j-1)$，有
$$
      \mathbb E_{\mathbb P}[(m)_{\downarrow j}p_{i,j}^2]
             =(\tau/2)^j\ell_i^{2j}\,\frac{j!}{(N/2)_{\uparrow j}},
           \qquad
      \mathbb E_{\mathbb P}\left[m\sum_i p_i^2\right]
                       =\frac{\tau}{N}\sum_i\ell_i^2 .
$$
后一式的 $\sum_i p_i^2$ 是取两份条件独立的编号位置时的碰撞概率。计算 $\sum_i d_i$ 需要另一份恒等式。

## 磁端平方的逐表误差

令 $M=\sqrt\delta\,z_\ell$，$Q=\sum H_i z_i^2$，$H_i$ 实且只支于 $\ell>0$。有精确等式
$$
  \boxed{\quad
    \left\langle |Q-M^2|^2\right\rangle_{J'}
       =\frac{4}{\tau^2}\mathbb E_{\mathbb P}
          \left[m(m-1)\left(\sum_i\frac{H_i}{\ell_i^2}d_i-\delta\right)^2
                       \right].
             \quad}                                                  \tag{4}
$$
共同零点取商零。确实将左边写成对 $m\ge2$ 的
$(Q-M^2)\Psi_{m-2}$ 在角变量中的平方范数之和，在 $y$ 上按 $d\nu/Z'$ 积分。$M^2\Psi_{m-2}$ 是 $(2\delta/\tau)\sqrt{m(m-1)}\,\Psi_m$，而 $Q\Psi_{m-2}$ 的第 $n$ 项系数为
$$
      \sum_i H_i r_i^2 c_{m-2}(n-2e_i)
            =\frac2\tau\sqrt{m(m-1)}\,c_m(n)\sum_i \frac{H_i}{\ell_i^2}d_i .
$$
当 $c_m(n)=0$ 时同样成立，因为左边每个有贡献的项都可把两个编号放回 $i$。这就证明 (4)。

置 $\mathbb P_j$ 为对 (1) 乘 $(m)_{\downarrow j}$ 再归一，$\ell$ 非零即可。还可将 (4) 写作
$$
     \frac{\langle |Q-M^2|^2\rangle_{J'}}{\langle |M|^4\rangle_{J'}}
        =\mathbb E_{\mathbb P_2}
               \left(\sum_i\frac{H_i}{\delta\ell_i^2}d_i-1\right)^2 ,
$$
因为 (4) 可取 $H=0$。

## 极点检验

采用[磁极点](polemode.md#固定增边参数)的三维最近邻、周期磁化率端点、W、可积二荷纪录及增边，取 $f\ge0$ 光滑紧支、$(f,f)_G=1$，$p_f=G*f$，$\alpha>0$。实际 $\ell_i$ 为 $\sqrt2 f(i/R)/(R^3\sqrt{g_R})$ 再除以趋于一的单轴标准差。先送偶周期热力学体积、格距，再送 $\delta\downarrow0$。则任意光滑测试 $v$ 有
$$
 \boxed{\qquad
       \frac{R^3g_R}{b_R}\sum_i v(i/R)d_i
             \ \longrightarrow\ \alpha\int v f^2 p_f^2
                                   \quad\text{于 }L^2(\mathbb P_2).
        \qquad}                                                     \tag{5}
$$
误差对上述定向分配一致，不需要 $b_R/g_R$ 有正下界。

确实，先取 $v\ge0$，令 $h=v f^2$ 不恒为零，
$$
             c_h=\frac\alpha2\int h p_f^2,\qquad
             H_i=\frac{\delta\, h(i/R)}{c_h R^3 b_R} .
$$
则 $H_i/(\delta\ell_i^2)=(1+o(1)) R^3 g_R\,v(i/R)/(2c_h b_R)$，其中乘数不依赖 $i$，只在 $\ell_i>0$ 看。由[无迹平方恢复 (1)](polemode.md#正秩一增边后一个高斯向量的二次型)，$Q-M^2\to0$ 于二阶均方，而 $\langle|M|^4\rangle\to8$。代入 (4) 即得 (5)。任意 $v$ 用非负窗相减即可。

与此相对，在同一 $\mathbb P_2$ 下，
$$
       \lim_{R\to\infty}
        \frac{R^3g_R}{\delta}\,
                  \mathbb E_{\mathbb P_2}\sum_i v(i/R)p_i^2
             =\frac1N\int v f^2                                      \tag{6}
$$
对每个固定 $0<\delta<1$ 已经成立。由 (3) 取 $j=1$ 后乘 $m-1$，得到
$$
 \mathbb E_{\mathbb P}[m(m-1)p_i^2]
       =\mathbb E_{\mathbb P}m b_i^2
       =\frac{\tau^2\ell_i^2}{4\delta}
                               \langle r_i^2 |M|^2\rangle_{J'} .
$$
按 (1) 下的 Poisson 读法，$\mathbb E_{\mathbb P}m(m-1)=
\tau^2\langle |M|^4\rangle_{J'}/(4\delta^2)$。而
$$
    R^3g_R\sum_i \ell_i^2 v(i/R)(r_i^2-2/N)\to0
                              \quad\text{于 }L^2(J') .
$$
后一式因原图上这是 $O(b_R)$ 乘固定光滑窗的一份无迹张量，固定 $\delta$ 时仍可用[增边下的高矩](polemode.md#固定增边参数)，且 $b_R\to0$。同一增边极限给 $\langle |M|^2\rangle_{J'}\to2$、$\langle |M|^4\rangle_{J'}\to8$。用 $R^3g_R\sum \ell_i^2 v(i/R)\to2\int v f^2$，即得 (6)。

所以按先格距后极点的顺序，先独立抽两份所得的碰撞概率均值，比同一份中取两个编号的碰撞概率均值大无界倍数。不能只用对两个不同编号的负相关上界取代同份内的概率。

## 只在一个二部类上取端

可以把 (5)、(6) 与第一节的乘积线性式同时使用。令 $I$ 为奇偶二部类之一，原来的 $\ell,H$ 在乘以 $2\mathbf1_I$ 后再作同样的标准差归一，$H$ 仍用原来的 $c_h$。此时 (5)、(6) 左边另除以二。

这里只需说明这个限制不改变磁极点的输入。在未增边图上，任一普通窗及任一二荷窗在权重乘 $2\mathbf1_I$ 前后的差趋零于二阶均方。确实，在归一化的两点和中，删去间距小于 $\epsilon R$ 的项所付费用一致随 $\epsilon\downarrow0$ 消失，见[短距估计](../polar/moment.md#极限的乘积)。其余各项用[归一核穿孔收敛](../tensor/apply.md#结论)，奇偶两类的 Riemann 和极限相等。任意固定阶的矩有界也仍成立，因为逐项可用大两倍的非负窗上控。故乘积矩及增边以前所用高斯向量都不变。新的普通窗仍非负，令其单轴方差为一，沿用原来的磁高斯指数上界即可传到增边图。最后 $H_i/\ell_i^2$ 在保留点上是原值的一半乘 $1+o(1)$，而 $\sum \ell_i^2 v(i/R)$ 是原值的两倍加 $o(1/(R^3g_R))$，得到所写的两个系数。
