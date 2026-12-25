# 逐批消元后只在一个随机剂量读普通桥

**研究推导，待复核。** 取[逐批报告](../../elliptic/forecast/clock.md)的有限连通零场铁磁球面图，$N\ge3$，$X,Y,Z$ 为带 $\sqrt2$ 的三根实轴，$f\ge0$，$D$ 为一组 $f_i>0$ 的点。设
$$
 M=X_f,\quad \delta=(\mathbb E M^2)^2-\mathbb E M^4/3,\quad
 r_i=\mathbb E[X_i M\mid Y],\quad I_i=\mathbb E[X_i M Z_i Z_f\mid Y].
$$
给定的是全图的真实 $Y$。实际只读 $D$，在时刻
$0=t_0<t_1<\cdots<t_K$ 依次获得 $O(t_j)=t_jY_D+W(t_j)$，$W$ 为独立标准布朗运动。用 $\mathcal F_j$ 表截至第 $j$ 批的报告，$d_j=t_j-t_{j-1}$。在 $\mathcal F_{K+1}$ 额外给出真实 $Y$。

[原创新式](../../elliptic/forecast/innovation.md#各自截断)先选一个时刻支付接地项，从此以后对带一访分母的预测增量在全时间积分。这里保留所有时间上的接地选择，精确解出放弃空间边以后的二次优化。每一行的答案是**普通桥下只选一档报告的预测能量**。时刻从高往低选，因此知道自己被选中也能提供预测信息。后文给出控制这项信息的办法。

## 随机选档与判据

逐行固定 $i\in D$，在本行暂记 $r=r_i,\ I=I_i,\ u=f_i,\ H=r/I$，并用
$$
       d\mu=I\,d\Pr/\mathbb E I,\qquad d\pi=r\,d\Pr/\mathbb E r .
$$
即 $\mu$ 为一访偏置，$\pi$ 为普通桥偏置。$H_j=\mathbb E_\mu[H\mid\mathcal F_j]=\widehat r_j/\widehat I_j$ 为两个后验均值的比。设
$$
 \Omega_K=\frac{t_K}{t_K+uH},\qquad
 \begin{aligned}
  \beta_j &= \frac{u}{t_j}\mathbb E_\mu[H\Omega_j\mid\mathcal F_j],\\
  a_j &= \frac{d_j\beta_j}{t_{j-1}+d_j\beta_j},\qquad
  \Omega_{j-1}=\Omega_j(1-a_j),
                  \qquad j=K,\ldots,1 .
 \end{aligned}                                                       \tag{1}
$$
各 $0<\beta_j\le1$，$a_1=1$。用独立种子按以下概率选 $\tau$，概率给定全部报告及真实 $Y$，
$$
  \Pr(\tau=K+1\mid\mathcal F_{K+1})=1-\Omega_K,\qquad
  \Pr(\tau=j\mid\mathcal F_{K+1})=\Omega_j a_j\quad(1\le j\le K).
$$
种子本身不提供给预测者。记 $\mathcal A_i$ 为所选档号及该档之前、含该档的记录，选到 $K+1$ 时包含真实 $Y$。设
$$
     D_i=\frac{\mathbb E r_i}{f_i}
           \mathbb E_{\pi_i}\left[
                 \mathbb E_{\pi_i}[Y_i\mid\mathcal A_i]^2\right].
$$
则
$$
     \boxed{\displaystyle
          \sum_{i\in D}\frac{(\mathbb E I_i)^2}{D_i}\le N^2\delta .}
                                                                        \tag{2}
$$
即使报告时刻相同，各行的档位可以不同。$\tau$ 不要求是正向停时。档位没有被用来控制实际精度或旋转，只在估计中出现。

## 对接地项和各批的平方同时取对偶

本行省略下标 $i$。由[多批旋转 (1)、(2)](../../elliptic/layer.md#同时控制)，取其逼近序列中的 $c=c_i$。使用空间能量中的 $u r c^2$ 和各批 $d_j I(c-b_j)^2$，放宽 $b_j$ 到任意 $\mathcal F_j$ 可测量，所得能量至少为
$$
  (\mathbb E I)\mathcal Q(c),\qquad
  \mathcal Q(c)=\mathbb E_\mu\left[
        (uH+t_K)c^2-\sum_{j=1}^K d_j (\mathbb E_\mu[c\mid\mathcal F_j])^2
                                \right].
$$
对任意 $c$ 有
$$
       |\mathbb E[rY_i c]|^2\le D_i(\mathbb E I)\mathcal Q(c).
                                                                        \tag{3}
$$
为推得 (2)，只须对每行使用 (3) 并让逼近误差趋零，因为用 $Y_i^2/2$ 测试给
$\mathbb E[r_iY_i c_i]\to-\mathbb E I_i/N$，见[逐批对偶证明](../../elliptic/forecast/clock.md#在每一批减去不可预测的部分)。若窗在 $D$ 外有零，可先加正底。固定图时在 $D$ 上 $H$ 有统一正下界，由 $I\le r^2$ 和 $r$ 有界得到。$r,I$ 几乎处处正，且 $\mathbb E_\mu H^2<\infty$，见[有限图界 (2)](../../saturation/newton/dual.md#有限图上的可积性)。去底时可在 (1) 的条件均值中写回 $\widehat{r\Omega_j}/\widehat I$，用有界收敛逐次取限。选中时的条件预测是 $\widehat{rY_i\Omega_j}/\widehat{r\Omega_j}$，故 (2) 也可取限。

现在证 (3)。所需最优常数 $D_i/(\mathbb E I)$ 等于
$\sup_c\{2\mathbb E_\mu[HY_i c]-\mathcal Q(c)\}$。用 $\mathcal F_j$ 可测的 $v_j$ 使
$d_j(\mathbb E_\mu[c\mid\mathcal F_j])^2$ 化为 $d_j(2v_jc-v_j^2)$ 的期望上确界，先对 $c$ 完全平方。于是上确界化为
$$
    \sup_{(v_j)}\mathbb E_\mu\left[
        \frac{(HY_i+\sum_j d_jv_j)^2}{uH+t_K}
                          -\sum_j d_j v_j^2\right].                   \tag{4}
$$
以下递推可在有界 $v_j$ 上进行。初始线性系数有界，二次系数至多 $1/(t_K+u\inf H)$，故每次最优解对有界的先前控制有界，最优 $c$ 也有界，且先限制到有界量不会改变上确界。

置
$$
    A_K=\mathbb E_\mu[(uH+t_K)^{-1}\mid\mathcal F_K],\qquad
    M_K=\mathbb E_\mu[HY_i/(uH+t_K)\mid\mathcal F_K].
$$
在第 $j$ 步，置 $x=\sum_{l<j}d_l v_l$，要最大化的是
$A_j(x+d_jv_j)^2+2M_j(x+d_jv_j)-d_jv_j^2$。最大值为
$$
       \frac{A_j x^2+2 M_j x+d_j M_j^2}{1-d_j A_j}.
$$
故 $A_{j-1},M_{j-1}$ 依次为 $A_j/(1-d_j A_j),M_j/(1-d_j A_j)$ 给定 $\mathcal F_{j-1}$ 的 $\mu$ 条件均值。由归纳 $0\le A_j\le(t_j+u\inf H)^{-1}$。最终 (4) 为
$$
    \mathbb E_\mu\left[
       \frac{H^2Y_i^2}{uH+t_K}+
                 \sum_{j=1}^K \frac{d_j M_j^2}{1-d_j A_j}\right].       \tag{5}
$$
核对 (1)，从末档递推得到
$$
  1-t_j A_j=\beta_j,\qquad
  M_j=t_j^{-1}\mathbb E_\mu[H Y_i\Omega_j\mid\mathcal F_j],
   \qquad
  1-a_j=\frac{t_{j-1}}{t_j(1-d_j A_j)} .
$$
确实 $1-t_{j-1}A_{j-1}$ 是 $\beta_j/(1-d_j A_j)$ 在前一档的条件均值。以 $m_j$ 表选中 $j$ 时的 $\pi$ 预测，有 $M_j=\beta_j m_j/u$。于是
$$
 \mathbb E_\mu\frac{d_j M_j^2}{1-d_j A_j}
             =\mathbb E_\mu\left[\frac{H}{u}\Omega_j a_j m_j^2\right],
 \qquad
       \frac{H^2Y_i^2}{uH+t_K}=\frac{H}{u}(1-\Omega_K)Y_i^2 .
$$
乘回 $\mathbb E I$，正好得到 $D_i$。这证明最优常数及 (2)。所称最优只针对 $\mathcal Q$，并未对含边导纳和导数的全部能量优化。

## 知道档位的选择效应

记 $y_k=\mathbb E_\pi[Y_i\mid\mathcal F_k]$，$y_0=0$，$y_{K+1}=Y_i$，$\Delta_k=y_k-y_{k-1}$。设 $L_k=\pi(\tau\ge k)=\mathbb E_\pi(1-\Omega_{k-1})$。任意 $p>2$ 有
$$
 \boxed{\displaystyle
    \sqrt{\frac{f_i D_i}{\mathbb E r_i}}
       \le C\sum_{k=1}^{K+1}\|\Delta_k\|_{L^p(\pi)}\,
                         L_k^{1/2-1/p}.}                             \tag{6}
$$
可让 $p$ 逐档不同。事实上考虑 $\mathbb E_\pi[\Delta_k\mid\mathcal A_i]$ 的二阶矩。在 $\tau\ge k$ 上至多付
$\mathbb E_\pi[(1-\Omega_{k-1})\Delta_k^2]$。对 $\tau<k$ 额外给出 $\mathcal F_{k-1}$，由 (1)，给定完整路径时选到每一更低档的概率均为 $\Omega_{k-1}$ 乘一份 $\mathcal F_{k-1}$ 可测量，且这些量之和为一。因此在该事件上只须付
$$
 \mathbb E_\pi\left[
   \frac{\mathbb E_\pi[\Omega_{k-1}\Delta_k\mid\mathcal F_{k-1}]^2}
        {\mathbb E_\pi[\Omega_{k-1}\mid\mathcal F_{k-1}]}\right].
$$
分母为零时取零。分母至少 $1/2$ 时将分子中 $\Omega_{k-1}$ 换为 $-(1-\Omega_{k-1})$ 后用条件 Cauchy，这部分至多付 $2\mathbb E_\pi[(1-\Omega_{k-1})\Delta_k^2]$。分母小于 $1/2$ 的事件概率至多 $2 L_k$，直接用条件 Cauchy，再对两部分用 Hölder，得到 (6) 中每一项对应的界。最后用三角不等式。这一步不能直接将选中档的预测当作 $y_\tau$。

## 只用单档的普通桥与一访密度比

对 $j=2,\ldots,K$ 置 $c_j=u d_j/(t_j t_{j-1})$，并置 $c_{K+1}=u/t_K$，$H_{K+1}=H$。则
$$
 \boxed{\displaystyle
     \max_{k\le j\le K+1}\mathbb E_\pi\frac{c_j H_j}{1+c_j H_j}
        \le L_k\le
     \sum_{j=k}^{K+1}\mathbb E_\pi\frac{c_j H_j}{1+c_j H_j}
                         \qquad (2\le k\le K+1).}                    \tag{7}
$$
确实令 $s_j=\mathbb E_\pi[\Omega_j\mid\mathcal F_j]$，由 (1)
$$
     \mathbb E_\pi[\Omega_{j-1}\mid\mathcal F_j]
                =\frac{s_j}{1+c_j H_j s_j}\qquad(j\ge2).
$$
右侧至多为 $(1+c_j H_j)^{-1}$，从 $s_j$ 扣去的差至多为 $c_jH_j/(1+c_jH_j)$。最末档直接成立。这证明 (7)。也可用较粗的真实横轴静态界
$$
                L_k\le \mathbb E_\pi\frac{uH}{t_{k-1}+uH}.
                                                                        \tag{8}
$$
这是因为 $\beta_{k-1}=1-t_{k-1}A_{k-1}$，递推中 $x/(1-d_j x)$ 递增凸，故 $A_{k-1}\le\mathbb E_\mu[(uH+t_{k-1})^{-1}\mid\mathcal F_{k-1}]$。用 $\beta_{k-1}$ 的定义换律即得。

## 可积二荷纪录上的用法

回到三维临界最近邻模型，按[上一批阈值及选态](../next/README.md#模型选态与判据)，用[有底的大窗](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)的假设和单位。$n=R^3,\ X=n g,\ |D|\asymp n,\ \mathbb E r_i\asymp\sqrt g,\ \mathbb E I_i\asymp b,\ u\asymp1/(n\sqrt g)$，$q=b/g$。取 $t_j=T_j/X,\ T_j=2^{j-1}$，则 $c_j\asymp\sqrt g/T_j$ 于 $2\le j\le K$。可用以下充分条件。在所用半径上，有固定正比例的根同时满足
$$
 \begin{aligned}
   \|y_j\|_{L^p(\pi)}&\le C(b/\sqrt g) T_j^\alpha,\\
   \mathbb E_\pi\min\{1,\sqrt g\,H_j/T_j\}&\le C T_j^{-\gamma}
                          \qquad (1\le j<\infty),
 \end{aligned}                                                       \tag{9}
$$
其中 $p>2,\ \alpha\ge0,\ \gamma(1/2-1/p)>\alpha$，常数一致。则 $\delta$ 有正下界，得到所需非高斯子列。第二行只检验**截断**密度比，完全没有 $H_j$ 大于阈值以后继续放大的费用。

证明时先在任一固定格盒送 $K\to\infty$。在 (6) 中末次 $Y_i-y_K$ 一致有界，$(1-\Omega_K)$ 期望趋零。其余各项中 (7) 右端的末档贡献也可以先去掉。事实上固定图上 $\mathbb E_\pi H<\infty$，故所有 $j$ 的 $\mathbb E_\pi H_j$ 都有界，由 $\mu$ 下的条件 Jensen 即得。于是 (7) 的右端至多 $C_{\rm graph} 2^{-k}$，给出 (6) 的可和支配。令 $K$ 趋无穷，得到以
$\sum_{j\ge k}\mathbb E_\pi[c_jH_j/(1+c_j H_j)]$
替代 $L_k$ 的上界，$k=1$ 时仍用一。对每个固定 $R$ 还可以在这最后一式中送热力学极限，因为[大窗去底](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)给 $\mathbb E_\pi H\le C_R$ 一致于充分大的周期图，而且各固定档只读有限坐标的后验矩，报告为非退化高斯混合，按有界收敛可传。两时增量也如此。若 (9) 成立，(6) 的级数至多为 $C b/\sqrt g$，即 $D_i$ 的上界至多 $C n b^2$。代回 (2) 即得断言。由[四点判据](../next/README.md#模型选态与判据)可传到 Wightman 截断四点。

例如 $q\gtrsim1$ 时，若普通桥预测可在某个 $p>4$ 控制到 $\sqrt g\,T_j^{1/4}$，则 $\gamma=1$ 足够。若 $q$ 趋零，(9) 第二行在过渡档可能不够灵活，可在 (6) 对这些档只用 $L_k\le1$，直接检验所得级数。这里未证 (9)，也未证存在满足判据的纪录。和对[一次截断](../../saturation/newton/window.md)直接积分相比，这个检验把过小一访的损失改成普通桥律下的有界读数，余下代价是控制选择事件与普通桥预测增量的相关。

## 保留大值事件与创新的相关

不必在 (6) 中使用更高的 $p$ 阶矩。对 $j\ge2$ 写
$e_j=c_jH_j/(1+c_jH_j)$，$e_1=1$。置
$$
   B_k=\Delta_k^2+\mathbb E_\pi[\Delta_k^2\mid\mathcal F_{k-1}].
$$
任意 $\epsilon>0$ 有下列同样只用逐档条件期望的版本，
$$
 \boxed{\displaystyle
    \frac{f_iD_i}{\mathbb E r_i}
       \le C_\epsilon\sum_{j=1}^{K+1}
       \mathbb E_\pi\left[e_j
                     \sum_{k=1}^j k^{1+\epsilon} B_k\right].}          \tag{10}
$$
确实在 (6) 的证明中，分母小于 $1/2$ 时的指示至多为
$2\mathbb E_\pi[1-\Omega_{k-1}\mid\mathcal F_{k-1}]$。故单个 $\Delta_k$ 的投影平方范数至多
$3\mathbb E_\pi[(1-\Omega_{k-1})B_k]$。又
$1-\Omega_{k-1}\le\sum_{j=k}^{K+1}e_j$ 逐份成立，因 $a_j\le e_j$，首末档按定义。加权 Cauchy 即证 (10)。

式 (10) 可以只在尾部使用。例如取 $2\le m\le K$，把 $k<m$ 的全部增量合并为 $y_{m-1}$，按条件期望收缩只付 $\mathbb E_\pi y_{m-1}^2$，其余使用 (10)，右侧两个和的下限都换成 $m$，权换成 $(k+1-m)^{1+\epsilon}$，最后两份费用再乘二。每个 $j\le K$ 的 $B_k$ 都在 $\mathcal F_j$ 上可测，所以这笔尾款的密度可直接写成
$$
       \frac{d(e_j\pi)|_{\mathcal F_j}}{d\Pr|_{\mathcal F_j}}
        =\frac1{\mathbb E r}
          \frac{c_j\widehat r_j^2}{\widehat I_j+c_j\widehat r_j}
        \le \frac1{\mathbb E r}
                \min\left(\widehat r_j,\ c_j\,\frac{\widehat r_j^2}{\widehat I_j}\right).
$$
与一访分母比值截断不同，超过阈值的部分仍保留在线性普通桥质量里。固定图上送 $K\to\infty$ 时，末档贡献至多为常数乘
$(K+1)^{2+\epsilon}\mathbb E_\pi(uH/t_K)$，二进取档时趋零。固定 $R$ 传到热力学极限的理由与上一节相同。
