# 指定有限组真实低权事件制备带荷乘积

**原格研究推导，待复核。** 以[一枚低权事件 (1)](seed.md#一枚的系数)为输入。写 $\Pi$ 为原格真角时间零面。用负半空间读数的真实预测代表向量，荷按其到达 $\Pi$ 时的方向编号。记
$$
       \Phi=\sum_{\chi\in I} c_\chi\phi_{v_\chi},\qquad
                 I=\{\chi:c_\chi>0\}.
$$
$I$ 取共轭封闭，故 $\Phi$ 自伴。对 $x_1,\ldots,x_j$ 在开负半空间内两两互离，$\Psi(x_1,\ldots,x_j)$ 是这 $j$ 枚 $\Phi$ 给平面的热向量，用[欧氏时序 (1)](../copy/euclidean.md#结论)且把左槽按实结构转回向量。其强连续性也由反射平方直接得到，允许相同时间的互离点。下文 $[\,\cdot\,]$ 表在 $\Pi$ 上的二阶强代表。

## 固定数目的位置

在开负半空间内取两两互离的紧长方盒 $A_1,\ldots,A_j$，体积均正。写
$$
         N(A)=\sum_{p/R\in A}\mathbf1_{E_p},\qquad
                  H(A)=\{N(A)\ge1\}.
$$
任意固定 $j\ge1$ 有
$$
 \boxed{\quad
   \left[U^j P\left(\bigcap_{i=1}^j H(A_i)\,\middle|\,\Pi\right)\right]
             =\int_{\prod_i A_i}\Psi(x_1,\ldots,x_j)\prod_i d^3x_i .
           \quad}                                                   \tag{1}
$$
右侧只在荷积 $I^j=\{\chi_1\cdots\chi_j:\chi_i\in I\}$ 上有支撑，在其中每一荷上几乎处处严格正。特别 $\langle I\rangle$ 中非平凡荷的底能均至少为三。在各个 $\chi\in I^j$ 上，任一二阶强代表 $h'$，$[h']=h\in\mathcal K_\chi$，有
$$
        \lim_{C\to\infty}\limsup
         P[|h'|^2\,;\ |h'|>C U^j]=0.                              \tag{2}
$$

先将 (1) 内的读数改作 $\prod_i N(A_i)$。对每组点在各自固定比例的小壁用[纯三次误差 (1)](seed.md#一枚的系数)。乘积给平面预测的二阶范数由各自 $m$ 之积乘固定常数控制。确实于给定 $\Pi$ 的两半边独立取样，把反射前后的 $2j$ 个位置同时给壁作条件预测，取绝对值，再按[同图多盒](../transmission/finite.md#一份真场上的多盒)删边。每处小壁内的字母与私有数也按本地真实核积分，反射的字母试验可用反射后的同一核。故乘 $U^j$ 后每组点总误差是 $o(R^{-3j})$。其余点行乘积经[原格点态识别](../extended/alphabet.md#一枚点的读法)给 $\Psi$。可以先在每个分离小壁换成对应正底的缩点代表，再按同一同时切盒估计二阶误差。固定分离紧集上收敛可取一致，因为任一位置列可再取极限，位移在小壁上一致连续。于是和式收敛到 (1) 的积分。

对 $N(A_i)$ 超过一的部分，用[两处见证 (8)](../closure/calibrate.md#内侧只留一枚)。每个不同分量给出一枚地方见证，彼此距离大于 $r=\lceil d^{-\xi/2}\rceil$，各距所在活动至多固定倍 $r$。故 $\binom{N(A_i)}{2}$ 由相应见证对的个数上盖，同一见证不会来自两枚不同活动。每一见证于半宽 $r/32$ 壁的 $m$ 至多 $C d^{3\rho/8}$，由[真实二阶起步](../equator/remainder.md#一枚外部乘子)及其自身对数幂支撑。删去正部时用
$$
   0\le\prod_i N(A_i)-\prod_i\mathbf1_{H(A_i)}
               \le \sum_i \binom{N(A_i)}2\prod_{k\ne i} N(A_k).
$$
每个其它盒仍用原来单点的固定比例小壁，与这对见证的小壁同时删边，反射后也如此。故乘 $U^j$ 后平面二阶误差至多
$$
             C U^j R^6 d^{3\rho/4}(R^3 a R^{-3})^{j-1}
                        =O(U R^6 d^{3\rho/4})=o(1).
$$
其中 $6\alpha<\rho/4$。这给 (1)。

严格时序的每个乘积在相应的荷上严格正，用[正热板 (1)](../fixed/fusion.md#结论)，其余荷的投影为零。体积积分保留严格正性。取所涉及的全部点在一只固定物理盒内，按相同分离小壁的证明，$U^j\prod_i\mathbf1_{H(A_i)}$ 在包住该盒的远壁有共同 $m$ 上盖，且高度至多 $U^j=d^{-j\gamma+o(1)}$。各盒可放在离平面充分远的位置，用[有限高度消去 (1)](../extended/admissible.md#结论)及[实际径向展开 (2)](../pairball/radial.md#结论)，整份热向量在非磁底能小于三的荷上为零。$\langle I\rangle=\bigcup_{j\ge1} I^j$，故得底能断言。

以 $B'\in[0,U^j]$ 表 (1) 的真实预测乘 $U^j$，$[B']=B$。物理角包含[保持模和正部](../cofinal/polar.md#实正锥与乘法)。因此
$$
    \limsup\|h'\mathbf1_{\{|h'|>2 C U^j\}}\|_2
                 \le 2\|(|h|-C B)_+\|_2\longrightarrow0
$$
由本荷上 $B>0$。这证明 (2)，与所用 $h'$ 的选取无关。

## 同一盒的两枚

取一只紧内长方盒 $A$。记 $N_\epsilon$ 为 $A$ 内满足 $|p-q|>\epsilon R$ 的无序低权对数，$H_\epsilon=\{N_\epsilon\ge1\}$。对任意 $\epsilon\ge0$，有
$$
         \left\| U^2 E_P[N_\epsilon-\mathbf1_{H_\epsilon}\mid\Pi]
                      \right\|_2
              \le C_A U^2 R^9 d^{9\rho/8}=o(1) .                    \tag{3}
$$
确实超过一的部分至多 $3\binom{N(A)}3$，由三处见证上盖。各见证小壁在同侧两两互离，且全部离开 $\Pi$ 正距，把原侧与镜侧的六处费用同时相乘即可。这里 $9\alpha<\rho/8$。特别，固定 $\epsilon>0$ 有
$$
  [U^2 P(H_\epsilon\mid\Pi)]
       =\frac12\int_{A^2,\ |x-y|>\epsilon}\Psi(x,y)\,d^3x\,d^3y .
                                                                    \tag{4}
$$
用 (1) 中计数乘积的证明，边界为零测，可直接取和式。下页保留 (3) 的一致误差，允许 $\epsilon$ 随原格一起下降。
