# 三次以上仍有统一空隙

**条件定理，研究推导待复核。** 取[一圈闭合](closure.md)的全格距共形磁场、非零应力、标准柱曲率及匹配单环。考虑内部 $O(2)$ 单态、按实际立方群为对角差型或面元剪切型的任意实格点模板。记其[固定极化](fixed.md#两个测试)为 $A=A_D,A_F$，模板支撑、形状及上确界均可随格距改变。

有一个 $\delta>0$，对上述所有读数、所有格距列及分离子列极限一致，使得
$$
  \boxed{\qquad
      \text{若局部预测次数至多 }3+\delta,\quad
                  Z=\lambda T(A)\quad\text{在点插入空间中}.
   \qquad}                                                          \tag{1}
$$
用[原格局部预测次数 (1)](tower.md)及其反射取商约定。$\delta$ 只断言存在，未给数值。

## 排除逼近三次的额外向量

先看可见部分。按[磁场的径向能级数](volume.md)，存在 $\delta_0>0$ 使磁词空间在 $(3,3+\delta_0]$ 没有能量。所以由[外测能带](energy.md)和[自旋二重数](single.md)，当 $0<\delta\le\delta_0$ 时，仍只有 $T(A)$ 的一个实倍数能被分离磁词看见。扣除这个倍数，仍有相同次数上界。

若 (1) 失败，可取 $\delta_j\downarrow0$，存在非零的磁不可见 $Z^{(j)}\in\mathcal V_{3+\delta_j}$。允许各向量在不同的点插入空间，由各自格距列实现。取一张固定坐标镜面，记距中心 $h$ 时的极限反射范数为 $\tau_j(h)$。它对每个 $h>0$ 连续且严格正，见[取商](tower.md#分离核与取商)，并在零附近为 $O_j(h^{-3-\delta_j})$。故可取
$$
        r_j\in\arg\max_{0<r\le1}r^{3+2\delta_j}\tau_j(r),\qquad
         \tau_j(u r_j)\le u^{-3-2\delta_j}\tau_j(r_j)
                    \quad(0<u\le1).
$$

这个控制对自由盒预测也有统一常数。取 $3+2\delta_j<4$，在[六条短方臂 (11)](../screen/crossbox.md#任意幂的传递)取指数五、初始物理半径 $t\ll u r_j$、目标 $u r_j$，即有
$$
     \limsup_{a\downarrow0}m_{\lfloor u r_j/a\rfloor}(Z_a^{(j)})
        \le C (t/(u r_j))^5 C_j t^{-3-\delta_j}
                 +C u^{-3-2\delta_j}\tau_j(r_j).
$$
对固定 $t$，所用镜面范数在正紧段一致收敛。第一项对每个固定 $j$ 令 $t\downarrow0$ 即消去。

用新格距 $a/r_j$，插入除以 $\tau_j(r_j)$。先固定 $j$ 送 $a$，所有可见磁配对仍为零，因磁单位在固定比例下[正则变化](../normalization.md)。再沿 $j$ 取对角列，在前 $j$ 个二幂半径保留上述统一上界至误差一，距一镜面的反射范数趋一，并使前 $j$ 份磁词紧表上的配对趋零。可用可数穷竭的互离紧集，上界先固定 $j$ 后由[混合核的局部一致性](visitor.md#混合分离核)得到。取对角时一并要求新物理支撑半径趋零。用 $m_l\le C m_k$ 对 $l\ge k$ 的比较填入二幂之间的半径，所得极限有次数三、磁不可见而反射范数非零。这与[至多三次的整个空间](closure.md#至多三次的整个空间)矛盾。

## 有限格点上的统一形式

固定 $0<\epsilon<\delta$，$X$ 为上述任一极化，支在 $Q_r$。用[反足系数](meter.md)的相同式子
$$
    \ell_n(X)=\frac{\pi |v|^3}{3\Delta\,A:(\widehat v\widehat v^t)}
        \frac{n^3 E[X(0)s^1_{nv}s^1_{-nv}]}{E[s^1_{nv}s^1_{-nv}]},
       \qquad
     N_n(X)=\max_{r\le k\le n}(k/n)^\epsilon k^3m_k(X).
$$
同一比较中全部 $X$ 使用共同的 $r$，允许大于实际支撑半径。存在非增的 $\omega(t)\downarrow0$ 及固定的 $C$，使 $n/r$ 充分大时
$$
 \begin{aligned}
       \sup_{n\le k\le2n}|\ell_k(X)-\ell_n(X)|
                                 &\le \omega(n/r) N_n(X),\\
       \sup_{n\le k\le2n} k^3 m_k(X)
                                 &\le C|\ell_n(X)|+\omega(n/r)N_n(X).
 \end{aligned}                                                       \tag{2}
$$
此外 $|\ell_n(X)|\le C N_n(X)$。这最后的界由半径 $n/32$ 的预测和两枚磁腿分别预测、再用正边界磁化界得到，见[固定读数的分离界](fixed.md#用一阶预测控制全分离核)。若 $N_n=0$，内域的预测已经为零。

对 (2)，沿 $n/r\to\infty$ 用 $Z_n=n^3 X/N_n(X)$，则
$$
               \limsup_n m_{\lfloor un\rfloor}(Z_n)\le u^{-3-\epsilon}
                         \quad(0<u<1).
$$
由 (1)，可抽取共同子列，$Z_n$ 在整个点插入空间只能等于 $-L T(A)$，其中 $L=\lim_n\ell_n(X)/N_n(X)$ 由反足三点读取。在 $k/n\to c\in[1,2]$ 处读同一三点，得 $\ell_k(X)/N_n(X)\to L$，因为 $k^3/n^3$ 与极限核三次权抵消。这给第一式。取[慢缩宽模板](visitor.md#所用应力的壳界) $Y_n$，则 $Z_n+L Y_n$ 的反射平方为零，因而每个固定比例上的自由盒预测趋零。对 $m_k$ 可统一由 $C m_n$ 压住，故上极限只付 $C|L|$ 的模板代价。若 (2) 不一致，取反例列即矛盾。
