# 单列二荷合格就够控制任意停止的未来时间

**研究稿，待复核。** 三维最近邻临界自由 XY。取[多枚小偶极](dipole.md)的记号，二进 $R$ 只要求
$$
                    \widehat b_R\le C_0 b_R,\qquad 3/2<\rho<2 .      \tag{1}
$$
固定 $cR\le|a-t|\le C R$，按二点归一的普通桥从 $a$ 到 $t$。$T_x$ 为实际时间，$m_R=R^3 b_R$。在到达步未读当次时间及是否终止前停止，允许额外随机性、筛选和不停。所选格点集合 $B\subset a+Q_{\lfloor C'R\rfloor}$ 只使用停下时已知资料。记 $\mathcal P$ 为已读前缀含停点，$T^+_x$ 为包括当前到达在内的后段时间。若未停，则求和为空。先在有限自由盒工作，估计均取自由穷竭上极限。

## 结论

有只依赖固定参数的 $\gamma>0$，对全部规则一致有
$$
 \boxed{\begin{aligned}
   \mathbb E\sum_{x\in B} T_x^+/m_R
       &\lesssim \left(\mathbb E|B|/R^3+1/R\right)^\gamma ,\\
   \mathbb E\sum_{\substack{x\in a+Q_{\lfloor C'R\rfloor}\\
                     \operatorname{dist}(x,\mathcal P)\le r}}T_x^+/m_R
       &\lesssim ((1+r)/R)^\gamma\qquad (0\le r\le R).
 \end{aligned}}                                                      \tag{2}
$$
未使用 W。[原来的体积估计](../clock/volume.md)对无纯接触的 W 上纪录使用二次矩。此处可用固定高阶把 $q=b/g$ 的变化吸收，无需普通上纪录或其它半径的良性。特别地，若再假设 W，则[无起点快离 (1)](../clock/start.md)对全部 (1) 的列成立，允许另有纯接触子列。

## 格点准备

由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)与[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，
$$
    G(a-t)\asymp g_R,\qquad
    R/h\lesssim g_h/g_R\lesssim(R/h)^\rho\quad(1\le h\le R).
$$
上界用 $g_h\lesssim X_h/h^3$ 及 $X_h/X_R\lesssim(h/R)^{3-\rho}$。因而
$$
       \frac{\widehat b_h}{g_h}\lesssim q_R(R/h)^{\rho-1},\qquad
                         q_R^{-1}\lesssim R^{\rho-1}.                \tag{3}
$$
由[最大相关的小盒估计 (1)](../transport/box.md)，在整个固定观测区域内有
$$
 \mathbb E\#\{x:\operatorname{dist}(x,\mathcal P)\le r\}
                                           \lesssim R^2(1+r).        \tag{4}
$$
确实按较近端点距离 $j$ 求和，$j\ge8(1+r)$ 部分用 $C(1+r)g_{\lfloor j/2\rfloor}/(j g_R)$，每层至多 $C j^2$ 点，而 $\sum_{j\le R}j(R/j)^\rho\lesssim R^2$。其余同[原式 (4)](../clock/volume.md#近端碰撞和步列的体积)。

固定所需阶数 $m$，$S(D)=\sum_{x\in D}T_x/m_R$。总时间在固定区域中有一致 $m$ 阶矩，边长 $l$ 的分格内 $S$ 的最大值有 $L^m$ 界 $C_m l/R$，格子可连同全部邻格。为核对确定端点，用[高阶分格](../branch/chain.md#实际时间的幂)中的奇数 $p>m$，使 $\sigma=(3-\rho)p-3-\rho>p$。在 $p$ 个标记及两端点互距至少 $d/L_0$ 时，给定固定充分大的分割数 $L_0$，用[时间的有源上界 (2)](../../embedding/association/harmonic-bridge.md#保留两根普通腿)和[行和界 (1)](../../embedding/association/harmonic-row.md#结论)，
$$
       \mathbb E\prod_{i=1}^p T_{x_i}
                  \lesssim_{p,L_0} b_R^p(R/d)^{\rho(p+1)} .
$$
这里行和取偶极长度为 $d$ 的充分小固定倍数，普通两端同付 $O(g_R(R/d)^\rho)$ 再除以 $G(a-t)$。有界 $d$ 可用 $T_x\le1$ 和 $b_R R^\rho\gtrsim1$。在边长 $d=L_0^j\le R$ 的嵌套分格置 $F(d)=\sum_D\mathbb E S(D)^p$，取 $L_0>2/c$ 使端点间距始终足够。按格内时间抽 $p$ 点，若发生碰撞或接近端点的概率至少一半，则某个子格承担固定正比例时间。余下样本用上式，于是
$$
                F(d)\le C_p F(d/L_0)+C_{p,L_0}(d/R)^\sigma .
$$
由 $F(1)\lesssim R^3/m_R^p\lesssim R^{-\sigma}$，取 $L_0^\sigma>C_p$ 迭代即得所需界。换一般边长只多付固定常数。特别在 $m$ 阶矩里，任意两枚时间相距小于 $l$，或一枚与起止端任一相距小于 $l$，合计至多 $C_m l/R$。逐样本用最大值乘总和的 $m-1$ 次方，作 Hölder 即得。

## 体积与空隙的付费

置
$$
  \Delta=2-\rho,\qquad \theta=\Delta/32,\qquad
  \zeta=1-\Delta/4,\qquad m\ge8/\Delta\ \text{为偶数}.
$$
先取 $1/R\le d\ll1$，当 $d R$ 足够大时再要求 $\operatorname{dist}(B,\mathcal P)\ge dR$。假定 $\mathbb E|B|\le C d R^3$。舍去 $|B|>R^3 d^\zeta$ 的样本，一阶时间贡献由 Markov 和总时间二次矩至多 $C d^{\Delta/8}$。其余把 $n=R^3 d^\zeta$ 作为样本体积上界。取
$$
             l=\lfloor R d^\theta\rfloor,\qquad
             s=\lfloor c_1 d R\rfloor .
$$
$c_1$ 充分小，$d R$ 足够大时 $s\ge1$、$C_1s\le dR$；$d$ 充分小时 $C_m s\le l\le |a-t|$。以下 $d R$ 有界时不用 $s$。

对后段时间的 $m$ 次方，舍掉非分离项至多付 $C_m d^\theta$。给定前缀，对互异 $x_1,\ldots,x_m$ 在剩余图上用[带符号切口 (2)](../branch/cumulant.md#带符号的格点恒等式)。每个次序的全部切口都在所选链上，取交替符号，因 $m$ 偶数，端点表为 $t-u$，二荷符号平衡。舍掉其它非负项，剩余半径因子已计入绝对时间。于是分离项的定标期望由[保留活动端 (1)](dipole.md#结论)在 $N\asymp R^3$ 的上界除以 $m_R^m G(a-t)$ 再乘仅依赖 $m$ 的常数控制，即至多
$$
    C_m (Q/q_R)^m(A/g_R)^{m+1}\,d^{\zeta(m-2)}.
$$
这里可先固定有限盒，再取上极限。由 (3) 和 $L=\lfloor l/512\rfloor\asymp l$，
$$
           Q/q_R\lesssim d^{-(\rho-1)},\qquad A/g_R\lesssim d^{-\rho\theta}.
$$
若 $dR$ 有界，用无需空隙的 $Q=1$ 版，(3) 仍给同样的界。由此分离项至多
$$
          C_m d^{\zeta(m-2)-(\rho-1)m-\rho\theta(m+1)}
               \lesssim_m d^2 .
$$
连同碰撞项，取 $m$ 次根再加过大体积的贡献，
$$
                     \mathbb E\sum_{x\in B}T_x^+/m_R
                                        \lesssim d^{\theta/m}.       \tag{5}
$$
大到固定比例的 $d$ 只须总时间界。

从距前缀不超过固定格点数的最内层开始，按二进层 $[dR,2dR)$ 用 (4)、(5) 几何求和，得 (2) 第二行。再取 $d=\max(1/R,\mathbb E|B|/R^3)$，内层用第二行，外层用 (5)。得到第一行，$\gamma=\theta/m$ 可用。允许先混合一组符合条件的起止端再以 Jensen 合并。

## 起点快离

现在另假设 W。沿 (1) 任一子列取一、二荷共同的分离极限。这正是[起点换窗 (2)](../clock/exit.md#小窗及结论)的假设。对每个固定小窗比例，停止时选出的低响应点集的体积比例期望趋零，代入 (2) 即得其后段时间期望趋零。由[混合起点的论证](../clock/start.md#混合起点)令小窗比例再趋零。该文[远端连续移动](../clock/start.md#端点的连续移动)只需磁核分离紧集上一致收敛及固定倍率比较，两者由 (1) 的合格壳比较和[分离解析图](../../embedding/association/harmonic-array.md#解析图)成立。在任意固定 $0<h<c$ 下，若 $T^-$ 表示第一次离开 $a+Q_{\lfloor hR\rfloor}$ 之前的实际时间，得到
$$
           \lim_{\delta\downarrow0}\limsup_R\sup_{a,t}
                    \limsup_{\rm box}\mathbb P_{at}(T^-\le\delta m_R)=0 .
$$
这里 $a,t$ 固定后取盒极限，最外层只在 $cR\le |a-t|\le C R$ 取上确界。结论针对从原磁端首次出发。尚未处理内部停止时的活动端，亦未从 (1) 得到全部尺度的合格性。
