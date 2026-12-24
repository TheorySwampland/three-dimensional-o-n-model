# 带内盒筛选的任意固定阶递推

**研究推导，待复核。** 沿用[任意固定阶的镜侧平滑](../summable/collar.md)及[四枚外腿替换](outer.md)的三维最近邻、固定有限 $N\ge2$、周期磁化率端点 $\beta_*$。先取热力学极限。本页把[带权反射](screen.md)的加性误差改到距离平方可和任意近的一侧。没有使用普通二点的下界。

## 结论

设内盒及其邻点支于 $Q_a$，$a\ge1$，$P,Q$ 为盒内任意两枚格点概率。取[净二荷记录](../arrival/weight.md#结论)的任一事件 $E$，记
$$
      F_E=L_{\mathbf1_E}z_P z_Q,\qquad
        X_t(E)=\int_E A(P,Q) B(v_t,v_t)\,d\omega,
$$
其中 $v_t$ 为[单桥壳](prefix.md)，故 $0\le X_t(E)\lesssim1$。记 $\gamma=1/4$，
$$
       r_t=(a/t)^\gamma+
                 \sum_{s\ge1}2^{-\gamma|\log_2(s/t)|}\eta_s^2 .
$$
本页 $s,t$ 取二进半径，$\eta_s^2$ 采用[盒缝三腿](../summable/cubic.md#结论)的定义，按每个定理所需的固定几何常数放宽一次。特别 $\sum_{t\ge a}r_t\lesssim1$，且 $r_s\le(t/s)^\gamma r_t$ 对 $s\le t$ 成立。

取 $m\ge0$ 固定，$Z_1,\ldots,Z_m$ 是任意普通体积磁窗，每枚为 $z$ 或 $\bar z$，高度至多 $Ct^{-5/2}$，支在 $ct\le |x|\le Ct$。取任一距原点与 $t$ 可比的坐标镜面 $\Theta$，所有窗与内盒在同侧，离面至少 $c't$。对每个固定 $0<\sigma<1$，当 $t\ge C_\sigma a$ 时有
$$
      \boxed{\qquad
          \left\|t F_E\prod_{j=1}^m Z_j\right\|_\Theta^2
                \lesssim_\sigma X_t(E)+r_t^{1-\sigma}.
            \qquad}                                                 \tag{1}
$$
常数也依赖 $m$ 和固定几何，不依赖内盒、筛选和任一内根。允许把 $\mathbf1_E$ 换成绝对值逐点不大于它的实筛选，因为在反射的两处盒缝上可取模上控。对 $Z_j$ 也可以先取绝对权。以下结论使用同一次几何放宽。

特别给定 $b_0\ge256$ 为固定二进整数，取 $H_t=v_{t/b_0}$。若 $s\ge t$，则
$$
    \boxed{\quad
        \int_E A(P,Q)\, |B(H_t,v_s-v_t)|\,d\omega
                 \lesssim_\sigma
                   \sqrt{\mathcal E(t,s)}
                      \sqrt{X_t(E)+r_t^{1-\sigma}} .
          \quad}                                                    \tag{2}
$$
确实在 (1) 取 $m=1$、外窗 $\bar z_{H_t}/\sqrt t$，以反端差的符号乘事件指示，再用[局部通量 (6)](../arrival/weight.md#读出盒缝的局部函数)即可。还可在右端把 $X_t(E)$ 改为 $X_{t/b_0}(E)$，由下文 (6)。这里是绝对值在积分号内的结论。

## 归纳命题

记 $\mathcal I_\beta$ 为 (1) 将 $1-\sigma$ 换成 $\beta$ 的结论，对每个固定 $m$、任意固定几何成立。$\mathcal I_0$ 由[去掉筛选](outer.md#带筛选的内读数)及固定阶逐对上界成立。下面证明
$$
                    \mathcal I_\beta\ \Longrightarrow\
                             \mathcal I_{(1+\beta)/2}
                           \qquad (0\le\beta<1).                    \tag{3}
$$
每次归纳在证明特定的 $m$ 时只用此前至多 $2m+1$ 阶及有限组固定几何。故可先给定最终的阶数、$\sigma$ 和几何，再从后向前有限次扩大 $\eta_t$ 的固定常数。扩大使已有不等式的右端只增不减，不需要无穷多个盒常数共用一列界。

## 一枚差窗的费用

假设 $\mathcal I_\beta$，记
$$
                 L_t=\sqrt{X_t(E)+r_t^\beta},\qquad
                               \theta=(1+\beta)/2 .
$$
对固定偶数 $k\ge2$，取 $k$ 枚普通体积窗，在 $F_E$ 以外总荷为负二。用准确二点定义它们的 Wick 排序，即对一切互不相交的位置配对集合求和，每个配对乘负的二点，未配对者保留读数。若 $Z_1$ 的权是 $t^{-1/2}L[\phi(\cdot/t)]$，$\phi$ 为支在固定紧环带中的实光滑函数，$L=-\Delta_{\rm lat}$，则
$$
               t\left|\left\langle F_E:Z_1\cdots Z_k:
                                       \right\rangle\right|
                           \lesssim \eta_t L_t .                    \tag{4}
$$
如[四枚普通腿的分面](outer.md#四枚普通腿中的一枚是-laplace)，把势按带号坐标分割，再把其余窗分为足够小的固定数目盒，对每项选一张面将第一片与内盒隔开，避开其余 $k-1$ 个小盒。始终有比例间隙，常数允许依赖 $k$。

对每一组跨面收缩，剩下的普通窗在各侧分别作 Wick 排序。含 $F_E$ 的一侧，展开内部收缩，用 $\mathcal I_\beta$ 逐项得至多 $C L_t/t$ 的反射范数。另一侧若仍含第一片，反射范数至多 $C\eta_t$。确实纯二点分拆只剩跨面配对，两枚 Laplace 腿合付 $C e_t^2$；含高阶累积量的分拆至多 $C_k d_t$，由[任意固定阶累积量](../summable/collar.md#两个最大值的证明)。若第一片已在跨面收缩中，该二点本身付 $O(e_t)$，其它普通项一致有界。这给 (4)。

若第一片位于 $s\ge C_k t$ 级并用 $s^{-1/2}L[\phi(\cdot/s)]$，其余普通窗仍是 $t$ 级，(4) 的右端可换成 $C\sqrt{t/s}\,e_s L_t$。确实第一片未收缩时，内组净荷为一或负一，对它用 $\mathcal I_\beta$ 在六个 $t$ 级面估计，再作[远面传播](../../continuity/prediction.md#结论)。第一片与其它窗收缩时二点已有 $C\sqrt{t/s}\,e_s$。所余的平衡乘积直至普通期望也至多为 $C L_t/t$，因为其余普通窗至少有两枚负腿，可选一枚分到方向片上，重新用前述分面，但不用 Laplace 的小量。远处格点离散误差的普通窗同理，只需去掉 $e_s$。

令 $Z_1$ 改为 $(v_t-v_{t/2})/\sqrt t$ 的任一荷色；也可以是两枚同一 $t$ 级、牛顿势在内区同为 $1/2$ 的固定光滑径向壳之差除以 $\sqrt t$。按[外部余尾](outer.md#外部余尾)，远壳 $s$ 上的第一片另乘 $O(\sqrt{t/s})$，离散误差另付 $O(s^{-2})$。于是 (4) 的右端改为
$$
              C L_t\sum_{s\ge t}(t/s)\eta_s
                             \lesssim \sqrt{r_t}\,L_t .             \tag{5}
$$
其余普通窗可在 $t$ 和 $t/2$ 间任意取。所有几何常数按这些固定比例放宽。

## 保留原来的二腿权

先用 $k=2$，两腿同为负号，故无内部配对。分别替换两腿可得
$$
             |X_t(E)-X_{t/2}(E)|
                        \lesssim \sqrt{r_t}\big(\sqrt{X_t(E)}
                                                   +r_t^{\beta/2}\big).
$$
由于 $r_t$ 一致有界，$\sqrt{r_t}\lesssim r_t^{\theta/2}$。因此
$$
     |\sqrt{X_{t/2}(E)}-\sqrt{X_t(E)}|\lesssim r_t^{\theta/2} .        \tag{6}
$$
确实在 $\sqrt{X_t(E)}\le r_t^{\theta/2}$ 时两端都直接受控；否则将差平方除以两根号之和。沿二进半径相加，用 $r_s\le(t/s)^\gamma r_t$，得
$$
           \sqrt{X_s(E)}\le\sqrt{X_t(E)}
                              +C(t/s)^{\gamma\theta/2}r_t^{\theta/2}
                      \qquad(C_1 a\le s\le t).                     \tag{7}
$$
这里及下文 $C_1$ 可用固定的充分大常数，满足上一步的几何要求。用 (5) 只作同层壳形状改变时，同样有 (6) 的上界。

## 高阶排序项的收缩

取 $k\ge4$ 偶数。令 $Z_{j,t}$ 是径向壳除以 $\sqrt t$ 的普通窗，各壳的母窗可取不同的固定形状，中心势同为 $1/2$。记
$$
            D_k(t)=t\langle F_E:Z_{1,t}\cdots Z_{k,t}:\rangle .
$$
按 (5) 逐腿替换并利用 Wick 排序的多线性，有
$$
   |D_k(t)|\le 2^{1-k/2}|D_k(t/2)|
                          +C_k\sqrt{r_t}\big(\sqrt{X_t(E)}
                                                    +r_t^{\beta/2}\big).
$$
最低尺度 $t_0\asymp C_1 a$ 由固定阶逐对上界得常数。因 $2^{1-k/2}\le1/2$，应用 (7) 后相加得
$$
    |D_k(t)|\lesssim a/t+
         \sum_{t_0\le s\le t}\frac st
             \left[(t/s)^{\gamma/2}\sqrt{r_t X_t(E)}
                     +(t/s)^{\gamma}r_t^\theta\right]
                \lesssim X_t(E)+r_t^\theta .                       \tag{8}
$$
混合幂使用 $(1+\theta)/2\ge\theta$。由 (6) 及同层壳形状比较，$k=2$ 的排序项也满足最后一个上界。对不同的两枚负向径向壳可直接用 (5) 逐腿替换，仍有该上界。

在普通乘积的 Wick 逆展开里，每次收缩删去一正一负，总荷仍为负二，故不会留下零腿。二点系数均有界，利用 (8) 就得到任意固定偶数枚径向外壳时
$$
          t\left|\left\langle F_E\prod_{j=1}^k Z_{j,t}
                                    \right\rangle\right|
                             \lesssim X_t(E)+r_t^\theta .           \tag{9}
$$
该式还适用于任意固定区域的非负体积窗，只需支在 $ct\le |x|\le Ct$。因为可以取支在稍宽紧环带的非负径向光滑母窗，其在所需范围有固定正下界，再规范中心势。由每条平面荷展开的非负性，上控这些腿仅损失固定倍数。

## 归纳闭合

对目标 $m$ 用[任意固定阶镜侧平滑 (1)](../summable/collar.md#结论)。镜侧给出 $m+2$ 枚普通窗，原来一侧另有 $m$ 枚，合计 $k=2m+2$ 枚，合成净荷负二。$h=\mathbf1_E$ 时 $h^2=h$。取绝对权后这正是 (9) 可用的读数，新增的 $\eta_t^2$ 也被 $r_t^\theta$ 吸收。得到 (3)。迭代有限次使 $\theta\ge1-\sigma$，证明 (1) 和 (2)。

上述证明在每次使用 (3) 时需要此前更高的有限阶数，常数未作阶数一致的控制。直接令 $\sigma=0$ 尚无根据。
