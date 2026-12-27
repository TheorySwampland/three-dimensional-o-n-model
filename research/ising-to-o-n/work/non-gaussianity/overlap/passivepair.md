# 四分量下三位置修正在绝对均值消失

**研究推导，待复核。** 取[直连末图的新桥](shadow.md#结论)的三维零场最近邻球面、偶周期磁化率端点、原温度周期热力学极限、W 及内端 $3/2<\rho<2$ 宽二荷纪录。假定小盒放大后直连稀疏。下文只取 $N=4$。

## 逐格取等

用 $i,j,k$ 表三枚真格点，它们在放大后的三个互离紧盒上取样。$\simeq$ 为 $d\ell(i)d\ell(j)d\ell(k)$ 的一次绝对误差趋零，$\lesssim_0$ 表正部误差同样趋零。用[三系数](fiber.md#全部磁阶)的 $C_{i,r},\chi_{i,r}$，则
$$
   \boxed{\qquad
       \chi_{i,r}\simeq1,\qquad
       0\le C_{i,r}\lesssim_0 1,\qquad
       (1-C_{i,r})G_{jk}^2
          \lesssim_0 \tfrac12(C_{j,r}G_{ik}^2+C_{k,r}G_{ij}^2).
          \qquad}                                                  \tag{1}
$$
因而[四次修正](stereo.md#同一零源下的角度) $\lambda_r\simeq0$ 对每个角系数均成立。[第三枚标记 (1)–(2)](trident.md#相同磁终窗)在四分量时，四项实际读数的收敛都在三格点的绝对均值内。对[末图三点圈](circuit.md#结论)也有
$$
          \mathbb E_* H_q(i,j,k)/b^3
                          \simeq L^2 H(x_i,x_j,x_k).                \tag{2}
$$
确实由[全磁阶式 (1)](fiber.md#全部磁阶)取二次，在[开路分解 (5)](trident.md#一条开路)中按角系数恢复每个读数。四分量的消元无核，故可用固定的有限维线性组合。

## 被动平面的普通腿

固定一个非负非零光滑内窗 $f$，与三盒有正距。记 $z=s^1+\mathrm i s^2,\ y=s^3+\mathrm i s^4,\ X=\sqrt2s^3$。在有限图给定两平面的振幅表时，两个圆周的角条件独立。设
$$
        A=z_w z_{w'}\bar z_i^2,\qquad
        B=y_j^2\bar y_k^2 X_f^{2n}\qquad(n\ge0).
$$
对固定振幅取角平均，两者皆为非负实数，分别随第一平面和第二平面的振幅不减。确实将 $X_f$ 展开成 $y,\bar y$ 的非负线性组合，平衡项都是非负系数乘振幅积与圆周余弦字符的均值。由[两块振幅比较](../../os/vector/cluster.md#振幅单调差与正链权)，
$$
        \int \langle B\rangle_q\,d\nu_i
                =\frac{\langle A B\rangle}{\langle A\rangle}
                      \le\langle B\rangle .                         \tag{3}
$$
等式是实配对中两个平面不能互接，故弱端只能经 $i$ 直接相连。$q$ 为该条直连桥的末图。此处只在原图使用两块振幅比较，不需要路径走完后的逐历史支配。

在 (3) 左边以 $e^{t X_f}$ 代替 $X_f^{2n}$，除以 $b^2$。记 $P_j=G_{x_j}(f),\ V=V(f,f)$。用[新桥三式 (1)](shadow.md#结论)逐固定系数得到
$$
 e^{t^2V/2}
     \left(4\alpha^2 C_{i,r}G_{jk}^2
          +2\alpha^2 t^2\chi_{i,r} P_jG_{jk}P_k
          +\tfrac{\alpha^2}4 t^4 P_j^2P_k^2\right)
                                                           +o_{L^1}(1).
                                                                    \tag{4}
$$
三项依次把 $j,k$ 留作余圈、放在同一条新桥上、分到两条新桥。核对中项，$X_f=(y_f+\bar y_f)/\sqrt2$，相反两枚普通端的两次指派与 $1/2$ 抵消。两枚标记给四种指派，指定的先后取两种次序合计的一半，还要除以 $2!$。故乘 $t^2$ 的正是该处第二式。末项的四枚普通腿各给 $1/\sqrt2$。

右边相同运算给 (4) 中两个修正都换为一。由[分离磁链](../duplicate/mixed.md#混色的分离极限)及[普通磁窗去碰撞](../offdiagonal/window.md)即可，因为原图 $K=4\alpha^2G^2$。不必控制 $n\to\infty$ 的级数余项。

先看常数，得 $C_{i,r}\lesssim_0 1$。对每个固定 $n\ge1$ 看 $t^{2n}$，消去相同的四腿项后，
$$
    \chi_{i,r}\ \lesssim_0\
        1+\frac{G_{jk} V}{n P_j P_k}(1-C_{i,r}) .
$$
$G_{jk},V$ 有界且 $P_j,P_k$ 有正底。先取格距上极限再令 $n\to\infty$ 得正部误差趋零。由 $\chi_{i,r}\rightharpoonup^*1$，负部也趋零。这一步只需固定阶磁矩，不把末图真二荷在条件普通磁场下直接换成原值。

## 同一平面的两个取向

将 (3) 中 $B$ 改为 $z_j^2\bar z_k^2$。先在同一圆周上对 $\operatorname{Re} A,\operatorname{Re} B$ 用余弦字符的 Ginibre 比较，再对两份递增的条件均值用振幅 FKG，得到
$$
        \tfrac12\left\langle AB+A\bar B\right\rangle
                \ge \langle A\rangle\langle B\rangle .
$$
对左边两个读数用[零磁阶的双边展开](stereo.md#常数项)，也可直接按平面配对。$AB$ 的弱端只能经 $i$ 或 $k$ 构成一份双边，$A\bar B$ 则为 $i$ 或 $j$。四点同圈由稀疏消去。按 $16\alpha^3 mb^3$ 除回，左边给
$C_{i,r}G_{jk}^2+(C_{j,r}G_{ik}^2+C_{k,r}G_{ij}^2)/2$，右边给 $G_{jk}^2$，得 (1) 最后一个比较。以上界及这份下界仍不能断言三份 $C_{i,r}$ 都取一。
