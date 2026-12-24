# 反射中看不见三荷时，三荷必须比对数凹上界再小一阶

**研究推导，待复核。** 三维最近邻球面模型，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，假设 $\limsup_R Rg_R>0$。这里只用[正振幅时的全列牛顿和二荷替换](../plateau/drift.md)，允许 $R b_R\to0$。把磁窗加在两枚高荷之间，比较两荷数相邻及隔一级时的根式交换。结论不预设三荷的轴值在相邻半径间可比。

## 一张镜面的四个量

取 $R=2^j$，$x=0,y=R e_1$，$z=s^1+\mathrm i s^2$，$C_k=\langle z_x^k\bar z_y^k\rangle$。于是 $C_0=1$，$C_1=g_R$，$C_2=b_R^2$。以 $\theta$ 为 $x,y$ 的中面反射，取 $\sigma$ 为以 $x$ 为心、支在半径 $\epsilon R$ 内的一枚固定形状光滑径向非负概率窗，$\epsilon>0$ 充分小。取 $u=\sigma/\sqrt{g_R},v=\theta u$。记
$$
    A_k=\langle z_x^k z_u\bar z_y^k\bar z_v\rangle,\qquad
    B_k=\langle z_x^k\bar z_y^{k-1}\bar z_v\rangle,\qquad
    D_k=\sqrt{A_k/C_k},\qquad
    E_k=B_k/\sqrt{C_k C_{k-1}} .
$$
$A_k$ 是净 $k+1$ 荷的镜射平方，$B_k$ 是净 $k$ 荷的镜射内积。$D_k$ 在 $k\ge0$ 取值，$B_k,E_k$ 在 $k\ge1$ 取值。实数均非负。

令 $h_j$ 为 $R$ 尺度非负厚壳，$V(x,h_j)=1$，$V(i,l)=\langle z_i\bar z_l\rangle$，并要求 $h_j\ge c \sigma^\theta/g_R$。例如用定标半径一附近严格正的光滑径向厚壳，$\epsilon$ 按它选取。置
$$
        a_m(j)=\frac{\langle z_x^m\bar z_{h_j}^m\rangle}{m!},
        \qquad d_m(j)=\frac{a_m(j)g_R^{m/2}}{\sqrt{C_m}} .
$$
目标上界 $C_m\lesssim R^{-m}a_m(j)^2$ 正等价于 $d_m(j)\gtrsim1$。

## 三荷的二分

有常数 $C$ 及 $\epsilon_R\to0$，使
$$
   \boxed{\quad
      \sqrt{\frac{C_3 C_1}{C_2^2}}\le C E_3
                        \le C'\big(d_3(j)+\epsilon_R\big).
          \quad}                                                    \tag{1}
$$
特别在左边有正下界的任意尺度列上得到目标上界。若沿某列 $d_3(j)\to0$，则同时
$$
               C_3=o(b_R^4/g_R),\qquad
               \frac{A_3}{C_3}\longrightarrow 3 .                 \tag{2}
$$
这里仍有两枚磁腿在高荷上发生收缩。独立于普通磁场的额外纯三荷若单独承担 $C_3$，则会给出 $A_3/C_3\to1$，不符合 (2)。

对整数 $k>l\ge0$，有限图上有
$$
   \boxed{\quad
      |D_k-D_l|\le(k-l)
              \sqrt{\frac{B_k B_{l+1}}{C_k C_l}} .
         \quad}                                                     \tag{3}
$$
确实以 $z_x^l\bar z_y^l$ 作公共背景。先对 $A_k$ 和 $C_l$ 用[常数一根式交换](../reconnect/exchange.md#结论)，选 $u$ 腿。以 $v$ 作伙伴给 $C_k,A_l$，其余 $k-l$ 种选择各给 $B_k$ 和 $B_{l+1}$ 的一对，必要时用镜面对称。反向以 $A_l$ 和 $C_k$ 作两表，仍选 $u$ 腿，此次除 $v$ 外的伙伴为另一表的 $x$。输出仍是上述两类。两式除以 $\sqrt{C_k C_l}$ 即得。$l=k-1$ 时右边为 $E_k$。反射 Cauchy 还给 $E_k\le D_{k-1}$。

由[固定替换 (3)–(4)](../plateau/drift.md#固定平滑的反射替换)和[二荷余核为零](../plateau/selector.md#牛顿平台上的二荷余核消失)，有
$$
          D_0\to1,\qquad D_1\to\sqrt2,\qquad
                 D_2\to\sqrt3,\qquad E_2\to\sqrt2 .               \tag{4}
$$
说明同号附加腿的替换。以 $\Theta$ 表反射并共轭，令 $c_R\sim b_R/(\sqrt2\,g_R)$ 为该文的平滑系数。则在中面有
$$
         \| (z_x^2-c_R z_\sigma^2)z_u\|_\Theta=o(b_R).             \tag{5}
$$
确实[允许普通窗经过的二荷估计](../offdiagonal/window.md#结论)给反射平方展开中各项的统一尺度，用两点分离的[磁链](../tensor/apply.md#结论)及余核消失取极限。也可先去掉普通腿靠近二荷的一个小盒，按该页 (1) 的小盒因子再放开。三根本侧腿同号，所有高斯配对都跨面，所以牛顿球平均以 $\sigma$ 替换 $x$ 对每一项都精确。反射平方内相应项完全抵消。这与原来的反号附加腿替换相同，此处不需控制本侧收缩。$D_1$ 只要普通分离磁矩，单点 $x$ 的普通腿可在反射前用[固定平滑](../plateau/drift.md#固定平滑的反射替换)的同一理由作半空间替换，或用分离点的四矩极限并按四腿上界放开对角。于是 (4) 的三个平方分别为 $1!,2!,3!/2!$。$E_2$ 用不带附加腿的二荷替换及普通磁矩即可。

在 $B_3$ 中只替换 $y$ 侧的 $z_y^2 z_v$。用 (5) 和**原本中面**的 Cauchy，
$$
        B_3\le \frac{c_R}{\sqrt{g_R}}
                   \langle z_x^3\bar z_{\sigma^\theta}^3\rangle
                         +o(b_R)\sqrt{C_3}.
$$
用 $h_j$ 的支配及正系数即得 (1) 右半。左半，先用 (3) 的 $k=3,l=2$，再用 $k=3,l=1$，得
$$
             |D_2-D_1|\le E_3+
                  2\sqrt{E_3 E_2\, C_2/\sqrt{C_3 C_1}} .
$$
左边由 (4) 有固定正下界，$E_2$ 有界，且 $C_3 C_1/C_2^2\le3/2$ 由[固定反号源的负实根 (4)](quartic.md#在剩余背景上移动次数)。这就给 (1) 左半。由相邻两项的 (3) 得 (2) 次式。

## 不可见的三荷加任意条磁腿

同一镜面上记
$$
          P_k=\frac{z_x^k}{\sqrt{C_k}},\qquad
          H_k=\frac{z_u^k}{\sqrt{k!}},
$$
用 $\langle \cdot,\cdot\rangle_\Theta$ 表镜射内积。若 $d_3(j)\to0$，对每个固定 $r\ge0$ 有
$$
  \boxed{\qquad
      \|P_3 z_u^r\|_\Theta^2\longrightarrow\frac{(r+2)!}{2!},
             \qquad
      \langle P_3 z_u^r,H_{r+3}\rangle_\Theta\longrightarrow0 .
           \qquad}                                                  \tag{6}
$$
首式从 $r=1$ 起已不同于与普通过零均值磁场独立的 $r!$。两式一起说明只留一次磁场插入的检验可能漏掉的部分必须具备什么平方范数。

为证，记
$$
      T_{k,r}=\|P_k z_u^r\|_\Theta,\quad
      A_{k,r}=C_k T_{k,r}^2,\quad
      B_{k,r}=\langle z_x^k z_u^r\bar z_y^{k-1}\bar z_v^{r+1}\rangle .
$$
有有限图估计
$$
 \begin{aligned}
      B_{k,r} C_{k-1}&\le (r+1)^2 B_k A_{k-1,r},\\
      |T_{k,r}-T_{k-1,r}|&\le
            r\sqrt{E_k T_{k,r-1} T_{k-1,r}}\qquad(r\ge1).
 \end{aligned}                                                       \tag{7}
$$
第一行对 $B_{k,r},C_{k-1}$ 冻结 $k-1$ 对 $x,y$ 后，选剩余的 $x$ 作根式交换，只有 $r+1$ 个 $v$ 伙伴。第二行先对 $A_{k,r},C_{k-1}$ 在同一背景上选 $x$，伙伴为 $y$ 及 $r$ 个 $v$。反向对 $C_k,A_{k-1,r}$ 选 $x$，伙伴为 $y$ 及另一表的 $r$ 个 $u$。因镜面对称，两次差的上界都是 $r\sqrt{B_k B_{k,r-1}}$。用 $B_{k,r-1}\le\sqrt{A_{k,r-1}A_{k-1,r}}$ 再除以 $\sqrt{C_k C_{k-1}}$ 即得。实际将第一行代入还给
$$
        |T_{k,r}-T_{k-1,r}|\le r^2 E_k T_{k-1,r-1}.
$$
反射 Cauchy 给 $E_k\le T_{k-1,1}$，所以从通常磁矩的 $T_{0,r}=O_r(1)$ 起全部固定 $T_{k,r}$ 有界，不要求真高荷在邻层放大可控。

对 $k=3$ 用 $E_3\to0$，则 $T_{3,r}-T_{2,r}\to0$。在 (5) 里换成任意固定数目 $z_u$，同一证明给
$$
          \big\|P_2 z_u^r-z_u^{r+2}/\sqrt{2}\big\|_\Theta\to0 .
$$
故有 (6) 首式。按 (7) 第一行，
$\langle P_3 z_u^r,P_2 z_u^{r+1}\rangle_\Theta\le (r+1)^2 E_3 T_{2,r}^2\to0$，与上式及有界性合用，得 (6) 次式。

## 四荷和单次降荷的限制

若 $d_4(j)\to0$，则
$$
   \langle P_4,H_4\rangle_\Theta\to0,\qquad
   \left\langle P_4,
            \frac{z_x^2 z_u^2}{\sqrt{C_2}}\right\rangle_\Theta\to0 .
                                                                    \tag{8}
$$
首式用厚壳支配。次式只须在 (5) 多放一枚同号 $z_u$，照原样以全部跨面的磁配对取限。还可用任意固定数目这种附加同号窗。

进一步，若 $E_4\to0$ 且 $d_3(j)\to0$，则 $D_4,D_3$ 均趋于 $\sqrt3$。若 $E_4\to0$ 而 $|D_3-D_2|$ 有正下界，则
$$
                         \frac{C_4 C_2}{C_3^2}\longrightarrow0 .
$$
确实用 (3) 比较 $4$ 与 $3,2$，$E_3$ 有界，重复 (1) 的左半证明。这里 $E_4\to0$ 是单独要求。若仅有 (8)，三荷侧带一枚同号普通腿的替换没有得到，不能自动把 $E_4$ 换成 $O(d_4)+o(1)$。

因此 (1) 保留了可能性 $C_3 C_1/C_2^2\to0$。当 $b_R/g_R\to0$ 时，对数凹只给该比的上界。即使三荷的相对系数远低于二荷的平方，也仍需处理 (2) 的剩余响应。
