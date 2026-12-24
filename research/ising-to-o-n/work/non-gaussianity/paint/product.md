# 互离同号高荷的最高磁系数恰为单点系数之积

**研究推导，待复核。** 用[局部位势](shift.md)的 $N\ge3$、W 和宽二荷纪录。令 $g=g_R,\ z=s^1+\mathrm i s^2,\ e=e_1+\mathrm i e_2$，并写 $f_R(i)=R^{-3}g^{-1/2}f(i/R)$。沿进一步共同子列，
$$
       g^{-k/2}\left\langle z_i^k\bar z_{f_R}^k\right\rangle
                   \longrightarrow c_k (G f)(x)^k,\qquad i/R\to x . \tag{1}
$$
对各光滑紧支窗和每个固定 $k$，这是[一点同号荷](../symmetric/root.md)在普通单位下的公式。这里可取 $1<\rho<3$，因为[局部性 (1)](shift.md#位势的局部性)也直接给出 (1)。确实单点场的零源正交不变性和旋转 $e\mapsto e^{\mathrm i\theta}e$ 只允许 $k$ 次项，比较 $F=t e_1 f$ 的 $k$ 次系数，常数即 $a_k=c_k/k!$。可在原点固定一个非零非负基准窗，抽取它的每阶系数。平移 $i$ 同时平移光滑窗，由[磁源主控](shift.md#取限及次数)容许这种变化，故任意位置和其它窗都得到同一常数。特别 $a_0=a_1=1,\ a_2=\alpha\lim b_R/g_R$。

## 结论

在任意有限个互离位置，对[位势展开 (1)](shift.md#位势的局部性)有
$$
    \boxed{\qquad  C_{(k_1,\ldots,k_n)}=\prod_j a_{k_j} .\qquad}     \tag{2}
$$
也即最高磁阶恰为每处的单点项相乘。允许各处不同的颜色平面、不同阶数、带号磁源。特别若 $d=\sum k_j$，磁源沿同一反号零方向时，
$$
   \frac{g^{-d/2}}{d!}\left\langle
                  \prod_j z_{i_j}^{k_j}\,\bar z_{f_R}^{d}
                                     \right\rangle
       \ \longrightarrow\ \prod_j a_{k_j}(Gf)(x_j)^{k_j}.
                                                                    \tag{3}
$$
这里 $i_j/R\to x_j$。磁系数不等于真实自旋矩的独立性，(3) 有 $d!$ 的编号数。对于指定配对的同图桥，(3) 给出在不同标记各指定**互不相交的桥编号组**同时接触时的精确一阶乘积式。

## 两个非负方向

固定零场图及反号源 $\bar z_{f_R}$，$f\ge0$。取任意两组非负同号源 $A,B$，记
$$
          Z(s,t)=\left\langle e^{s z_A+t z_B+\bar z_{f_R}}\right\rangle ,
                     \qquad s,t\ge0 .
$$
由[同号 Rayleigh 符号](../reconnect/pin.md#钉点后的同号源)及[重复方向三阶符号 (2)](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，
$$
             0\le -\partial_s\partial_t\log Z(s,t)
                               \le -\partial_s\partial_t\log Z(0,0).
$$
三阶符号的证明在反号源取倒数后对所有正坐标成立，再取边界值，正负背景可独立。分别积分给
$$
       e^{-\Delta st} Z(s,0)Z(0,t)\le Z(s,t)\le Z(s,0)Z(0,t),
                  \qquad \Delta=-\partial_s\partial_t\log Z(0,0).  \tag{4}
$$
$Z(0,0)=1$。取 $A=g^{-1/2}\delta_{i_j}$，$B$ 为其余位置的这种源的固定非负组合。$\Delta$ 逐项是
$$
     g^{-1}\left[
        \langle z_{i_j}\bar z_{f_R}\rangle
                      \langle z_{i_l}\bar z_{f_R}\rangle
             -\tfrac12\langle z_{i_j} z_{i_l}\bar z_{f_R}^2\rangle
                  \right],\qquad l\ne j ,
$$
由普通磁 Wick 取零，允许窗腿与点槽靠近，见[前两个导数 (5)](shift.md#消去一个实磁方向)。这里没有对同一点的两个普通腿使用 Wick。

对各位置逐一用 (4)。每个单点因子的完整生成式由其一次项控制，直接对自身用同号二阶符号。系数非负，故可同时传到复紧集并比较每个混合系数，得到 (3)。在 (2) 中最高系数已知与颜色无关，用全体 $v_j=e$ 和 $F=e_1 f$ 取最高齐次项就给 (2)，因为恰有与每个指定正荷对应的一枚负腿，$\sqrt2$ 的两端因子与取 $s^1=(z+\bar z)/2$ 的因子抵消。

## 不同组的共同访问

用[同图的单实色单位](contact.md#有限图结论)，取 $r=\sum_j r_j$ 条桥，规定第 $j$ 组 $r_j$ 条均读 $i_j$ 处的实际时间。每条桥只属于一组，全部端窗都为 $f_R$。切口上的方向全部为 $e$。同方向零内积迫使每条桥恰有一次切口。由[同点时间乘积 (1)](../symmetric/shared.md#一处四荷给出确切接触质量)同样的编号计算，
$$
    \int\prod_{j}\prod_{a\text{ 属第 }j\text{ 组}} T_{i_j}^a\,d\Pi_r
         =\frac{\left\langle\prod_j z_{i_j}^{2r_j}
                                   \bar z_{f_R}^{2r}\right\rangle}
                     {2^r(2r)!}.
$$
所以除以 $g^r$ 后趋于 $\prod_j 2^{-r_j} a_{2r_j}(G f)(x_j)^{2r_j}$。同一桥在不同位置带多枚标记时所需的是更低磁阶，不能由此式直接推出独立。
