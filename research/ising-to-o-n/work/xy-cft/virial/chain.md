# 真二荷纪录的单段延拓和同号内腿增益

**研究推导，待复核。** 取[有效荷比](effective.md)的三维临界自由 XY、$A_s,B_s,\Theta_s,\widetilde\Theta_s,\Lambda_s,l_s$。固定 $3-\alpha<\rho<3$ 如[非高斯纪录](slope.md)，$\alpha<1/4$。在二进半径中令
$$
        \mathcal K=\{k:B_k=b_k\},
        \qquad U_s=\inf_{k\in\mathcal K}\Theta_k\max(1,s/k)
                                    \quad(s\ge1).
$$
$\mathcal K$ 含一。$U$ 递增且 $U_t/U_s\le t/s$ 当 $t\ge s$。记 $k(s)$ 为不超过 $s$ 的最后一个 $\mathcal K$ 半径。

## 真二荷之间

对全部 $s$，
$$
 \boxed{\quad
       \Theta_s\lesssim U_s\le (s/k(s))\Theta_{k(s)} .
       \quad}                                                       \tag{1}
$$
下面的证明无需四点 Wick 反设。沿用[普通臂的两种端点 (3)](../../non-gaussianity/ratio/arm.md#两种端点)中不依赖该反设的单步比较
$$
          \frac{P(te_1)}{g_t}\gtrsim (k/t)\frac{P(ke_1)}{a_k}
             \qquad (k\le t,\ g_t\gtrsim a_t).
$$
这里 $P$ 为普通无限臂一访，$g_t=G(te_1)$。该文只有紧随其后的固定倍率强化才在此步使用 Wick，亦见[两方向的纪录传递 (1)](../winding/record.md#两方向的纪录传递)。

取 $t$ 为达到 $A_s$ 的二进半径。则 $g_t\asymp a_t=A_t$ 且 $\Theta_t\asymp\Theta_s$，用[辅助端的包络比较 (2)](local.md#可调的辅助端)。给定 $k\in\mathcal K$，若 $t\le k$，由单调性即有 $\Theta_s\lesssim\Theta_k$。否则用上式与[一访的上界及纪录处下界 (1)、(3)](../../embedding/association/residence-power.md#结论)，得
$$
           \frac1{\Theta_s}\gtrsim \frac{P(te_1)}{g_t}
                    \gtrsim \frac{k}{t\Theta_k}.
$$
所以 $\Theta_s\lesssim \Theta_k\max(1,s/k)$，证明 (1)。

下记 $k=k(s)$。从 $k$ 到 $s$，有
$$
 \begin{aligned}
       B_s&\asymp(k/s)^\rho B_k,\\
       \frac{A_k}{A_s}&\asymp (s/k)^\rho\frac{\Theta_k}{\Theta_s}
                    \ge c(s/k)^{\rho-1}\frac{U_s}{\Theta_s},\\
       \frac{U_s}{\Theta_s}\,\frac{\Theta_s}{\Theta_k}
                    &\le s/k .
 \end{aligned}                                                       \tag{2}
$$
最后一行特意保留乘积。后续分别在开腿和短偶极上用到这两个比。

## 用距离链保留真实分母

令 $p,q,a,b$ 为任意点，$d=r(p,q),u=r(a,b)$，$t$ 为两对之间最短的 $r$ 距离，$M_G=G_{pa}G_{qb}+G_{pb}G_{qa}$。沿用[有效四腿 (2)](effective.md)的 $\Psi$。有
$$
   \boxed{\quad
      C(p+q-a-b)
       \lesssim M_G\,\Psi(u,t)\,
          \min\!\left(\Psi(d,t),\frac{U_d}{\widetilde\Theta_t}\right).
       \quad}                                                       \tag{3}
$$
特别地，两枚外腿允许重合，即使其实际方向二点远小于盒平均仍适用。

第一种上界已由该文给出。只须在 $U_d/\widetilde\Theta_t$ 小于充分小的模型常数时证第二种。由 (1) 及 $U$ 的倍率上界，$d/l_t$ 充分小。取使
$$
            \Theta_k\max(1,d/k)\le2 U_d
$$
的 $\mathcal K$ 半径 $k$。可令 $k/l_t$ 也充分小，因为若 $k\ge c l_t$，按[真实荷比的倍率比较 (1)](ratio.md)，$\Theta_k\gtrsim_c\widetilde\Theta_t$。在 $p$ 邻域的 $O(d+k)$ 距离内，每条到 $a,b$ 的二点仍与原值可比，且相应一访与二点之比至多 $C/\widetilde\Theta_t$，由[有效四腿的相对梯度](effective.md#半径与真荷)。

在该邻域内用至多 $C(1+d/k)$ 段、每段长不超过 $k$ 的格点链连接 $p,q$。因 $\Theta_k/\widetilde\Theta_t$ 充分小，每段 $v,w$ 均可用[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)，得
$$
     C(v+w-a-b)
        \lesssim \Theta_k \big(C(2v-a-b)+C(2w-a-b)\big)
        \lesssim M_G\,\Theta_k\,\Psi(u,t)/\widetilde\Theta_t .
$$
末项再用[有效四腿 (2)](effective.md)的内点重合情形，外点对应的 $\Psi$ 得以保留。按[共同锚点的三角式 (3)](../pole/split.md#裂腿三角和短段)，将每段除以 $G_{va}G_{wa}$ 后沿链直接相加，无逐段倍率。乘回 $G_{pa}G_{qa}$ 就得到 (3)。

## 径向间隙

取 $\lambda=3/4$。记 $P_+=\{p,q\},P_-=\{a,b\}$，$h_\pm$ 与 $l_\pm$ 分别为每对的最大及最小 $s$ 半径，$E$ 为两对径向间隙。设
$$
 \begin{gathered}
   S(P_+)=
    \begin{cases}
      \min(1,\Lambda_d/\Lambda_{h_+})^{1-\lambda},&p\ne q,\\
      1/\widetilde\Theta_{h_+},&p=q ,
    \end{cases}\\
   J(h,l)=\min(1,U_h/\widetilde\Theta_l)^\lambda
                               (\Lambda_h/\Lambda_l)^{1-\lambda}
                                          \qquad(h\le l).
 \end{gathered}
$$
另一对同样定义 $S$，并置 $J(E)=J(\inf E,\sup E)$，空间隙取一。令 $W_{\rm near}(P_+,P_-)$ 为[局部密度费用](price.md)的四个异号对邻近倍率乘积 $U(P,N)$，单对指数 $\kappa$ 可增大为 $24$。则
$$
          C(p+q-a-b)\lesssim M_G\, S(P_+)S(P_-)\,
                         J(E) W_{\rm near}(P_+,P_-).                 \tag{4}
$$
先设 $t\asymp t_0=\max(l_+,l_-)$。若 $h_+<l_-$，则 $t\asymp l_-$。当 $p\ne q$ 时，取 (3) 的两个上界分别按 $1-\lambda,\lambda$ 插值，用 $d\le 2h_+$ 和 $U_d\le 2U_{h_+}$ 即得。若 $p=q$，用
$$
    \frac1{\widetilde\Theta_{l_-}}
        \lesssim\frac1{\widetilde\Theta_{h_+}}
                    J(h_+,l_-),
$$
这是 (1) 与[有效荷比的比例 (1)](effective.md)的结果。外侧的 $S$ 由 $\Psi(u,t)$ 给出。反向间隙同理。若两区间相交，直接用[原有效四腿 (2)](effective.md)。若 $t<t_0/8$，用[局部密度费用的空表证明](price.md#同步归纳中的改动)，把 (3) 的右边下标 $t$ 换成 $t_0$。按有效荷比的固定幂比较，这一步额外损失至多 $C(t_0/t)^{3(\rho-1)+2\gamma}$，已由最短异号对支付。
