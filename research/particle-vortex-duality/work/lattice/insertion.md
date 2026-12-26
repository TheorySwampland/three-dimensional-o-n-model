# 逐尺度插入物质回路

**研究推导，待复核。** 改用[物质闭游走](../gauge/coulomb.md#闭游走的充分条件)和[涡线角](maxwell.md#定理二分出-coulomb-自能)的同一份正概率律，在普通齐次 GG 上估计单极的余因子。插圈只花所选回路的长度，无须把它所在盒的全部四次势去掉。本页用真实裸质量，允许其为负。

## 结论

沿[原 GG 参数及有界物理质量平移](upper.md#结论)，固定有限个非零整数荷 $d_j$，$\sum d_j=0$，令 $q=\sum d_j\delta_{x_j}$，点间最小格步距离 $r\ge1$。用 $c=g^2/(4\pi^2)$ 和[每点指数](index.md)记 $\alpha=\sum_j\Delta_{d_j}$。先取任意共同周期热力学聚点，则
$$
       \boxed{\qquad
            0<H_q=e^{E_q/(2c)}z_q\le C\min(r,g^{-1})^{-\alpha}.
                    \qquad}                                        \tag{1}
$$
常数不依赖最远两点间距。与[短距两面估计](fusion.md)相比，这里只作上界，距离范围更大。例如固定正物理电荷和固定物理分离的单位荷两点，仅扣点状自能后至多 $C g^{2\Delta_1}$。本页还给出保留长回路的相对近似。以下各固定 $g,q$ 先在充分大有限环面上推导，记 $G=G_n$，$P=1-DGD^*$，$u=-DGq$，$\mathcal R=*d$。

## 包含全部绕数的标记律

恢复复标量角，单点变量 $y_x=\rho_x^2$。写
$$
    a=3+m_{\rm b}^2/2=3+O(g^2),\qquad \lambda=\kappa g^2,\qquad
    M_h=\frac1{h!}\int_0^\infty y^h e^{-ay-\lambda y^2}dy .
$$
在[Poisson 公式 (4)](maxwell.md#定理二分出-coulomb-自能)真空下，将 $W(k)$ 按有根有向闭游走 $\gamma$ 展开。记 $N_\gamma$ 为各条步列的重数，$n_x(\gamma)$ 为访问次数，不计末端重复的根点，$I_\gamma$ 为有号边链。约束及联合权为
$$
 \begin{aligned}
      \mathcal R^* k&=\sum_\gamma N_\gamma I_\gamma,
          \quad [k]\in\mathbb Z^{\rm edge}/D\mathbb Z^{\rm site},
          \quad h_x=\sum_\gamma N_\gamma n_x(\gamma),\\
      &\quad e^{-g^2\|Pk\|^2/2}
      \prod_\gamma\frac1{N_\gamma!}
              \left(\frac{2^{-|\gamma|}}{|\gamma|}\right)^{N_\gamma}
                        \prod_x M_{h_x}.
 \end{aligned}                                                       \tag{2}
$$
在 Fourier 展开中可选各圈方向使上述符号成立。入出半边在每个点配对给 $h_x!$，重复、切点和圈排列给所示分母，见[闭游走权](../gauge/coulomb.md#闭游走的充分条件)。$h_x$ 给定时可保留径向变量，密度正比于 $y_x^{h_x}e^{-ay_x-\lambda y_x^2}$。未加条件时各个 $y_x$ 的边缘正是原真空的模长平方。归一后记 $E$，则
$$
       H_q=E e^{-2\pi i\langle u,k\rangle},\qquad
       E e^{g\langle Pk,v\rangle}\le e^{\|Pv\|^2/2}
                                                   \quad(v\text{ 实}). \tag{3}
$$
第二式由同一 Poisson 公式在实源 $2\pi v/g$ 下及真空特征函数上界得到。约束只固定总绕数，未将每个绕圈删去。

对一条可缩闭游走选整数填面，星号后为 $T_\gamma$，$\mathcal R^*T_\gamma=I_\gamma$。插入算子 $S_\gamma$ 给 $N_\gamma$ 加一、$[k]$ 加 $[T_\gamma]$，置
$$
 \begin{aligned}
    w_\gamma&=6^{-|\gamma|}/|\gamma|,\qquad
    r_\gamma=
     e^{-g^2\langle Pk,PT_\gamma\rangle-g^2\|PT_\gamma\|^2/2}
           3^{|\gamma|}\prod_x\frac{M_{h_x+n_x(\gamma)}}{M_{h_x}},\\
    T_\gamma^{\rm ins} V&=r_\gamma\,V\circ S_\gamma .
 \end{aligned}
$$
对于任意可积测试，逐项消去一条圈给
$$
       E[N_\gamma V]=w_\gamma E[T_\gamma^{\rm ins}V] .               \tag{4}
$$
删除时 $[k]$ 也同时回移，不需要标记其它圈的填面。多个 $T_\gamma^{\rm ins}$ 彼此交换，乘积中比值依次约去。有限环面上本页只选有限个圈型。任意固定阶的插入比值可积，下节给出界。

## 混合差分

写 $B_\gamma=\|PT_\gamma\|+\|n(\gamma)\|_2$。若每一条所选圈满足 $g B_\gamma\le1$，则对任意固定阶 $m$，允许圈重复，
$$
    E\left|\prod_{j=1}^m (T_{\gamma_j}^{\rm ins}-1)\,1\right|
                       \le C_m\prod_{j=1}^m (g B_{\gamma_j}).       \tag{5}
$$
这是控制大荷列表所需的高阶界。以下记 $l_j=|\gamma_j|$。在 (2) 给定 $k,N$ 后，按上述条件律抽 $y$。对每次插入再在每点独立抽
$L_{j,x}\sim{\rm Gamma}(n_x(\gamma_j),a)$，形状为零取常数零，$a$ 为速率。取两份共同的独立标准实高斯表 $Z,W$，分别指标于点和对偶边。置
$$
  U_j=(3/a)^{l_j}\exp\left[
   -g^2\langle Pk,PT_{\gamma_j}\rangle + i g\langle W,PT_{\gamma_j}\rangle
   -2\lambda\langle y,L_j\rangle+i\sqrt{2\lambda}\langle Z,L_j\rangle
                          \right].
$$
对任意子集 $J$，$\prod_{j\in J}T_{\gamma_j}^{\rm ins}\,1$ 恰是 $\prod_{j\in J}U_j$ 的条件平均。确实，高斯项各自产生总和的平方代价。站点 Gamma 卷积将 $h_x+1$ 的形状增加总访问数，原有的 $e^{-\lambda y_x^2}$ 连同新项成为
$e^{-\lambda(y_x+\sum_{j\in J}L_{j,x})^2}$，给 (2) 的精确比值。这与[带占时的回路强度](../gauge/bridge.md#标记有向圈的强度)使用相同的站点计算。展开乘积得 (5) 中的差分正是 $\prod_j(U_j-1)$ 的条件平均。

对每个固定 $p<\infty$，$\|U_j-1\|_{L^p}\le C_p g B_{\gamma_j}$。具体地，$l_j\le\|n(\gamma_j)\|_2^2$，故 $l_j|\log(3/a)|\le Cg^2 l_j\le Cg B_{\gamma_j}$。由 (3)，规范实线性项的 $L^{2p}$ 范数至多 $C_p g\|PT_{\gamma_j}\|$，其指数有一致固定阶矩。纯虚规范项也有同样线性界。Gamma 占时给 $\|\|L_j\|_2\|_{L^{2p}}\le C_p\|n(\gamma_j)\|_2$。最后由[统一径向尾](../diagonal/density.md#零背景的常模和涨落)，$\|\langle y,L_j\rangle\|_{L^{2p}}\le C_p l_j$，该项在指数中实部非正。用 $|e^z-1|\le |z|(1+e^{\Re z})$ 即得。Hölder 证明 (5)。

## 选圈和每个尺度的确定相位

令 $U$ 为不超过 $\min(r,1/g)$ 的最大二次幂，按 $b=1,2,4,\ldots,U$ 分档。选 $0<\beta<1/3$，置 $K_b=(U/b)^\beta$。在第 $b$ 档记 $\Gamma_b$ 为满足下列条件的闭游走，
* 长度 $b^2\le l<4b^2$，根点距某荷至多 $K_b b$；
* $g B_\gamma\le1$。

填面取于根点半径 $l+2$ 的盒内，各反向圈用相反的表。环面边长先大到这些盒均可缩。记
$$
       z_\gamma=e^{-2\pi i\langle u,T_\gamma\rangle},\qquad
       D_b=\sum_{\gamma\in\Gamma_b}w_\gamma(1-z_\gamma)\ge0 .
$$
由方向反转 $D_b$ 实。以下两组估计对所有这些档同时成立，涉及 $u$ 的部分允许有限环面趋无穷时消失的附加误差，
$$
  \sum_{\gamma\in\Gamma_b} w_\gamma g B_\gamma
           \le C g b K_b^3,\qquad
  \sum_{b\le v}D_b=\alpha\log v+O(1)
                  \quad(1\le v\le U,\ v\text{ 为二次幂}).          \tag{6}
$$

给定根点和长度 $l$ 的普通游走桥有 $E_{\rm br}B_\gamma^2\le C l$。先看访问次数平方和，每对时刻相差 $j$ 的重合概率至多 $C(1+\min(j,l-j))^{-3/2}$，用两段的返回概率乘积除以总返回概率，再对两时刻求和。对 $\|PT_\gamma\|^2$，抽独立标准高斯 $v$，按[局部原始势构造](attenuation.md#回路相位二次式的两个界)取盒内散度零的链表 $a$，使 $\mathcal R a=Pv$。每链 $E_v a_e^2\le C$，常数对 $l$ 一致。于是 $\|PT_\gamma\|^2=E_v(\oint_\gamma a)^2$。桥正反两半分别相对自由游走有有界密度，给定 $v$ 时自由链积分为鞅，按步等距再平均 $v$ 只付 $Cl$。这证明两个二阶估计。

暂不加 $g B_\gamma\le1$ 限制，每档总权至多 $C K_b^3$，因根点数至多 $C(K_b b)^3$，每个偶数 $l$ 的回返概率至多 $Cl^{-3/2}$。由上段得到 (6) 第一项，且删去大 $B_\gamma$ 的损失至多 $Cg^2 b^2 K_b^3$。还原所有远根点对每档 $D_b$ 的改变量至多 $C/K_b$，由[距离大于步长平方根时的根点尾界](string.md#每一回路长度的相位损失)。这两组误差按 $b$ 求和均为 $O(1)$，因 $gU\le1$。对全部根点的和应用[可和的桥比较](holonomy.md#定量的桥比较)及[远荷分解 (2)](fusion.md#布朗回路的有限部分)，第 $b$ 档为
$$
       \sum_{b^2\le l<4b^2,\ l\ {\rm 偶}}\frac{2}{l}\sum_j C_{d_j}
                           +O((b/r)^{1/2}+b^{-2\sigma}).
$$
由于 $b\le U\le r$，余项仍可和。调和和即给 (6) 第二项。

## 从长圈到短圈恢复相位

以连续参数 $t$ 顺次遍历各档，从最大档到最小档，每档占一单位区间，总时间记 $T$。在本档中，各 $\zeta_\gamma(t)$ 同时由一沿弦线性变到 $z_\gamma$，之前取一，之后保持终值。令 $\Gamma=\bigcup_b\Gamma_b$，写
$$
 \begin{aligned}
    F_t&=e^{-2\pi i\langle u,k\rangle}
           \prod_{\gamma\in\Gamma}
                        (\zeta_\gamma(t)/z_\gamma)^{N_\gamma},\qquad
          |F_t|\le1,\quad E F_T=H_q,\\
    \mathcal A_t&=\sum_{\gamma\in\Gamma_b}
               w_\gamma(z_\gamma-1)(T_\gamma^{\rm ins}-1).
 \end{aligned}
$$
$F_0$ 保留未选的全部相位，包括整体绕数。因 $F_t\circ S_\gamma=\zeta_\gamma(t) F_t$，(4) 给任一固定 $V$ 的微分式
$$
           \frac d{dt} E(F_t V)
                      =-D_b E(F_t V)+E(F_t\mathcal A_t V).
                                                                    \tag{7}
$$
直接对整数幂求导再删一圈，在弦经过零时也不必除以 $\zeta_\gamma$。允许 $V$ 为有限多个插入算子的乘积作用于一，此时 (4) 对绝对值及上节的有限矩保证逐项微分。

写 $D=\sum_bD_b$，由 (5)–(7) 有
$$
       \boxed{\qquad
              H_q=e^{-D}\big(E F_0+O(gU)\big).
             \qquad}                                               \tag{8}
$$
取整数 $m$ 使 $m(1-3\beta)>\alpha$。从 $T$ 往回对 (7) 作常数变易，迭代 $m$ 次。第 $j<m$ 阶是 $e^{-D}$ 乘
$$
       \int_{0<t_j<\cdots<t_1<T}
                E(F_0\mathcal A_{t_j}\cdots\mathcal A_{t_1}1)\,
                   dt_1\cdots dt_j .
$$
零阶就是 (8) 的主项。正阶由 (5) 及 (6) 第一项，积分绝对值至多 $C_j(\sum_b gb K_b^3)^j\le C_j'(gU)^j$。余项有同样的 $m$ 重积分，但用 $F_{t_m}$，前因子为 $\exp(-\int_{t_m}^T D_{b(t)}dt)$。若最早时刻 $t_m$ 位于 $b$ 档，则另外各时刻都在不大于 $b$ 的档。除以 $e^{-D}$ 后，余项的绝对值至多
$$
    C_m\sum_{b\le U}\left(\frac Ub\right)^\alpha
                    \left(\sum_{v\le b}gv K_v^3\right)^m
       \le C_m'(gU)^m
         \sum_{b\le U}(b/U)^{m(1-3\beta)-\alpha}
       \le C_m''(gU)^m .
$$
这里用 (6) 第二项比较此前已恢复相位的各档之和，所有 $b,v$ 和都只取二次幂。该余项正是需要高阶差分之处。得 (8)，并由 $|E F_0|\le1$ 及 (6) 得 (1)。当 $gU\to0$ 时，(8) 将剩余尺度问题归到一份模至多一的未选相位平均；尚未证明它在固定物理分离的下界。
