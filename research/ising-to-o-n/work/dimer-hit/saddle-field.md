# 增广条件下的实场逆矩阵与单点磁化

## 条件

取有限零场单位球面铁磁，$N\ge2$，取非负窗口 $U$。在模型上加同轴场
$r e\cdot S_U$，$S_U=\sum U_i s_i$，$e$ 为单位轴，$r\ge0$。以下假设对所有 $r>0$，在原模型接一个单位球面自旋 $s_p$，边作用 $r s_p\cdot S_U$ 后，对每个 $i$ 都满足[增广条件 (1)](saddle-port.md#结论)。例如

* 至多 $n$ 点的任意图可取 $N\ge N_1(n+3)$，此时允许任意非负 $U$，见[有符号比较](saddle-signed.md#定理)。
* [指定窗口的层次模型](saddle-port.md#结论)可有任意多个起始块，$U$ 取最后的指定窗口。单点起始时允许所有 $N\ge2$。

只需处理与正场连通的分量，其余部分按独立性保留零场值。令
$$
 \begin{gathered}
  m_i=\langle e\cdot s_i\rangle,\qquad d=N-1,\qquad e'\perp e,\quad |e'|=1,\\
  L_{ij}=\operatorname{Cov}(e\cdot s_i,e\cdot s_j),\qquad
  T_{ij}=\operatorname{Cov}(e'\cdot s_i,e'\cdot s_j),\\
  V=L+dT,\qquad G=V(0)=(\langle s_i\cdot s_j\rangle_0).
 \end{gathered}
$$
这里 $G$ 是实际二点。各矩阵在有限场强下正定，因每个非零的实线性读数在全支撑上不恒定。$\partial_i$ 表示给第 $i$ 点另加纵向场的导数。下面的 $e_i$ 是顶点标准基列。不同于向量轴 $e$。

## 逆矩阵的对角下界

对每个 $i$ 和 $r>0$ 都有
$$
 \boxed{\qquad
         \partial_i V^{-1}\ \succeq\
                          \frac{(N+1)m_i}{N^2-m_i^2} e_i e_i^{\mathsf T}.
       \qquad}                                                      \tag{1}
$$
因此
$$
 \begin{aligned}
  V(r)&\preceq
  \left[G^{-1}+\operatorname{diag}
            \left(\int_0^r U_i\frac{(N+1)m_i(t)}
                                  {N^2-m_i(t)^2}\,dt\right)\right]^{-1},
               \\
         L(r)&\preceq \frac1N V(r) .
 \end{aligned}                                                       \tag{2}
$$

为证，固定 $s_p=e$。由[增广条件的单点写法 (9)](cubic/lip.md#增广条件的单点写法)，对所有实列 $w$ 有
$$
 -w^{\mathsf T}(\partial_i V)w
       \ge \frac d{m_i}\big((T-L)w\big)_i^2
                   +\frac{(N+1)m_i}{1-m_i^2}(Lw)_i^2.               \tag{3}
$$
也可以在增广条件中测试 $S_w+c s_p$，对 $c$ 配方。$m_i>0$ 在所取分量内成立，且有限场强下 $m_i<1$。把 (3) 右端按 $(Vw)_i=d((T-L)w)_i+N(Lw)_i$ 作 Cauchy 估计，所需因子为
$$
             d m_i+\frac{N^2(1-m_i^2)}{(N+1)m_i}
                       =\frac{N^2-m_i^2}{(N+1)m_i}.
$$
用 $V^{-1}$ 共轭即得 (1)。对 $r$ 积分得 (2) 第一项。第二项来自[平面荷方差差](cubic/charge-pole.md#结论)的 $T-L\succeq0$。若部分 $U_i=0$，可先只对这条横纵比较在严格正的窗口上应用全图定理，再取极限。

若假设允许所有非负方向，同号纵向两点非负，故 $m_i(r)\ge \ell_N(rU_i)$，其中
$\Phi_N(t)=\int e^{t s^1}\,d\sigma(s)$，$\ell_N=(\log\Phi_N)'$。确实固定第 $i$ 点场强，逐个增大其它场，所用纵向协方差由带外点的两键下界得到。只有第 $i$ 点受场时，其零场边缘是均匀球面。故可将 (2) 的第 $i$ 个对角增量削弱成只含该点场强的显式量
$$
                       \frac{N+1}{N^2}\log\Phi_N(r U_i).
$$
在只有一个指定方向时，上述逐坐标增大不一定保持假设；这时保留 (2) 的积分形式。

## 逆磁化函数

固定一个受场连通点 $i$，记 $m(r)=m_i(r)$ 和 $\chi=m_i'(0)=(G U)_i/N$。则
$$
        \boxed{\qquad
          m'(r)\left(\frac{m(r)}r\right)^{N-1}
                            \big(1-m(r)^2\big)^{-(N+1)/2}
                 \quad\text{随 }r>0\text{ 不增}.
                   \qquad}                                         \tag{4}
$$
特别地，
$$
 N\int_0^{m(r)}\frac{u^{N-1}\,du}{(1-u^2)^{(N+1)/2}}
                  \le (\chi r)^N,\qquad
     m(r)\le \frac{\chi r}
             {\sqrt{1+\frac{N+1}{N+2}(\chi r)^2}}.                  \tag{5}
$$
右边第二式在大场还应与一取小，第一式在 $m\uparrow1$ 时仍有发散约束。

事实上在 (3) 取 $w=U$。旋转对称性给 $(TU)_i=m/r$，$(LU)_i=m'$，并且
$$
          \partial_i(U^{\mathsf T} V U)
                =m''+\frac d r\left(m'-\frac mr\right).
$$
最后一式是对共同向量场 $y$ 的 Laplace 算子与单点纵向导数交换，再把 $y$ 取为 $r e$。代回 (3)，得到
$$
           m''\le m'\left[\frac d r-\frac{d m'}m
                                    -\frac{(N+1)m m'}{1-m^2}\right].
$$
这恰好是 (4) 的微分形式，推导不需要除以 $m'$。在零处 (4) 的值为 $\chi^N$，积分即得 (5) 第一式。为得第二式，置 $a=(N+1)/(N+2)$。有
$$
        \frac{d}{du}\left(\frac{u}{\sqrt{1-a u^2}}\right)^N
           =N u^{N-1}(1-a u^2)^{-(N+2)/2}
           \le N u^{N-1}(1-u^2)^{-(N+1)/2},
$$
用的是 $\log(1-a u^2)\ge a\log(1-u^2)$。积分整理即可。

## 零场的四阶后果

对 $U\ge0$、任意实测试列 $w$，有
$$
 \boxed{\quad
   \frac2N\langle S_U\cdot S_w\rangle_0^2
             -\operatorname{Cov}_0(|S_U|^2,|S_w|^2)
       \ge \frac{N+1}{N^2}
                \sum_i U_i(GU)_i (Gw)_i^2 .
       \quad}                                                       \tag{6}
$$
把 (1) 用 $V$ 共轭，乘 $U_i$ 求和，在 $w$ 上测试，再除以 $r$ 送 $r\downarrow0$。左边用
$$
 \left.\frac{d^2}{dr^2}\right|_{0} w^{\mathsf T} V(r) w
  = \frac1N \operatorname{Cov}_0(|S_U|^2,|S_w|^2)
                          -\frac{2}{N^2}\langle S_U\cdot S_w\rangle_0^2
$$
即可。等价地，只在一阶激励点 $i$ 处使用 (3)，给出带 $s_i\cdot S_U$ 的同类估计。取 $w=U$ 再由四阶旋转对称性，得到单分量四阶累积量的下界
$$
       -\operatorname{cum}_4(S_U^1)
          \ge \frac{3(N+1)}{N^3(N+2)}
                         \sum_i U_i(GU)_i^3.                        \tag{7}
$$
(7) 也可由 (5) 在零点的三阶项逐点相加得到。

这些均是有限图结论。若将 (7) 以固定尺度磁窗的方差平方归一化，右侧只有
$\sum_i U_i(GU)_i^3/(U^{\mathsf T} G U)^2$ 的量级。它在很多扩散窗口上趋零，因而不能用 (7) 单独推出临界场非高斯。
