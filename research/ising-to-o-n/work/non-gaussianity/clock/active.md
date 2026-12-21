# 任意停止以后的一访换终点

三维最近邻临界自由 XY。以下用[时间矩](../branch/chain.md#实际时间的幂)的格点单位 $g_R,b_R$ 和普通桥。先给一个有限图公式。它把一访中活动端的损失与外加探针的损失分开。后一种可以用[删链后保留外加读数](../branch/erasure.md)估计。两种损失涉及的位置抽样不同，需要区分。

## 当前图的一次比较

图上取任意 $p_i\in[0,1]$，边强 $p_i p_j J_{ij}$。所有矩的每根外腿也乘所在点的 $p$。记相应的二点为 $F_{ij}$，同号三点为
$$
          U_x(i,j)=p_x^2 p_i p_j
                  \langle z_i z_j\bar z_x^2\rangle_p .
$$
下标可用权线性延拓。任取两个正数 $g_R,b_R$。对格点权 $k,l$ 与一枚活动点 $u$ 写
$$
 \begin{array}{lll}
     A_x(k)=F_{xk}/\sqrt{g_R}, &
     B_x(k,l)=U_x(k,l)/(2b_R), &
     D_x(k)=B_x(u,k),\qquad \ell_x=F_{ux}/\sqrt{g_R}.
 \end{array}
$$
$u$ 与 $x$ 不必分开。若 $k,l\ge0$，$A_x(k)>0$，则置 $r=A_x(l)/A_x(k)$，有
$$
 \boxed{\quad
 \begin{aligned}
   \left|D_x(l)-r D_x(k)
        -\frac{\ell_x}{A_x(k)}B_x(k,l-rk)\right|^2
      &\le\frac{2\ell_x D_x(k)}{A_x(k)}
                           \big[-B_x(l-rk,l-rk)\big]\\
      &\le\frac{4\ell_x D_x(k)}{A_x(k)}\,r B_x(k,l).
 \end{aligned}
 \quad}                                                            \tag{1}
$$

用[背景核的半正定差 (2)](../../switch/background.md#同时对所有端点的矩阵不等式)，乘入端点半径，知 $B_x$ 在 $\ker A_x$ 上半负。在此子空间对两向量
$$
                   l-r k,\qquad \delta_u-\ell_x k/A_x(k)
$$
作 Cauchy–Schwarz。第二个向量的负二次型至多 $2\ell_x D_x(k)/A_x(k)$，因其余两项非正。两向量的交叉项正是左侧绝对值中的三项，另一向量的负二次型至多 $2r B_x(k,l)$。这给出 (1)。特别必须保留 $B_x(k,l-rk)$。例如在一条长链上取首尾 $x,u$，$k=\delta_u,l=\delta_x$，两单位均取一，写 $g=F_{xu},K=\langle z_x^2\bar z_u^2\rangle$。略去这项会要求 $(g-K/g)^2/4\le K(1-K/g^2)/2$。小正耦合固定、链长 $n\to\infty$ 时各键角增量独立，$K/g^2=(I_2 I_0/I_1^2)^n\to0$，故该简化不成立。直接对秩一核与 $B_x$ 的差作 Cauchy–Schwarz 会在活动端留下 $g_R/b_R$ 的因子。(1) 用一访本身支付该项。

## 截止到任一前缀

取非负起点权 $f$，对任一终点权 $l\ge0$ 记
$$
                  d\Pi_{fl}=\sum_{a,b} f_a l_b\,d\mu_{ab}.
$$
普通桥 $\mu_{ab}$ 总质量是原图 $G_{ab}$。从 $a$ 开始，允许读初始点、每步位置和已耗时间，不预读终点。用同一规则停止，允许永不停止，取在停止时可判别的事件 $E$，只保留停下且未完结的样本。可把这种筛选直接并入停止规则。令 $u$ 是当时活动点，$p_i^2$ 为各处剩余时间。每一处最初有一个单位。由[前缀密度](../competition/stop.md#连续时间与改换终点)有不依赖 $l$ 的正测度 $d\nu$，使
$$
 \begin{aligned}
          \Pi_{fl}(E)&=\int F_{ul}\,d\nu,\\
       \int_E\frac{T_x^{\rm after}}{b_R}\,d\Pi_{fl}
                     &=\int D_x(l)\,d\nu,\qquad
         \int\ell_x\,d\nu=\Pi_{f,\delta_x}(E)/\sqrt{g_R}.
 \end{aligned}                                                       \tag{2}
$$
这里 $T_x^{\rm after}$ 是停止后在 $x$ 的实际时间。确实前段步权、已读时间、到达时配分比、起点权及事件指示组成 $d\nu$，后段在剩余图上照常积分。单次标记用[时间密度 (3)](../speed/residence.md#确定半径的比较)，$p_x^2$ 将后段相对份额恢复成原图时间。即使一个终点可能在停止前就被经过，(2) 也成立。下文只须每次到达而未读该次时间时的停止。

记 $\int_D$ 为对所选格点集取 $R^{-3}$ 倍的计数积分，与 $d\nu$ 可交换。允许在该乘积空间上任取可测子集 $\mathcal A$，譬如 $x$ 到前缀的距离够大。在 $\mathcal A$ 上若
$$
                A_x(k)\ge t,\quad A_x(l)\le C,\quad
                          B_x(k,l)\le C ,
$$
其中 $t>0$，则
$$
 \boxed{\quad
  \int_{\mathcal A} D_x(l)
     \le \frac{C'}t\left(\int_{\mathcal A} D_x(k)
               +\int_{\mathcal A}\ell_x
                 \right) .
 \quad}                                                             \tag{3}
$$
积分同时用两种测度。在 (1) 取平方根，用 $B_x(k,l-rk)\le B_x(k,l)$ 及两项的算术几何平均。亦可直接在[同号三角式 (3)](../../large-charge/collisionlimit.md#两条格点比较)中取 $u,l,k$。这个换终点式只要求一份剩余二点下界。$B_x(k,l)$ 只要上界，可把图恢复到全格。

## 高斯列上的定量区别

设 $f,k,l$ 分别为三个固定的非负光滑紧支窗按
$$
              k_i=k(i/R)/(R^3\sqrt{g_R})
$$
等式取权，均不恒零。采用[磁链闭合](../branch/identity.md)的假设。在有界空间区域 $D$，若这批位置上
$$
         A_x(k),A_x(l),B_x(k,k),B_x(k,l),B_x(l,l)
$$
分别与
$$
      Gk,\quad Gl,\quad \alpha(Gk)^2,\quad
                       \alpha(Gk)(Gl),\quad \alpha(Gl)^2
$$
在 $x/R$ 处的差都不超过 $\epsilon$，则 $r$ 与 $(Gl)/(Gk)$ 相差 $O(\epsilon)$。这里 $Gk$ 为连续核的卷积，在紧集上有正下界。因二次型及 $B_x(k,l-rk)$ 在极限比例均为零，(1) 左侧的附加项至多为 $C\epsilon\ell_x$，故 (1) 第一行给出
$$
      \int_{\mathcal A}
            |D_x(l)-(Gl)(x/R)D_x(k)/(Gk)(x/R)|\lesssim\sqrt\epsilon .
$$
右边使用 (2) 及全程时间矩的有界性，$D$ 放在任一固定大盒中即可。该式也可带任意绝对值至多一的前缀及点位测试。

小体积的例外集还**不能**用此式处理。$\int d\nu$ 本身不一定有界，且 $D_x(l)$ 读到的是未来驻留位置，可能自适应地选中外加探针误差大的点。下文的[起点换窗](exit.md)只在 (3) 中用一个近端窗，给出若起点快离成立，这类异常必须达到的强度。
