# 真实交点切出的两条交替弧都趋于长弧

**原格推导，待复核。** 三维临界自由 XY，取[非零全格距磁极限](../normalization.md)及齐次场 $h$，$c_*a_s\le m=M(h)\le\epsilon_0 a_s$，$U=\langle z_0^2\rangle_h\asymp b_s$，$q=hms^3\to0$。沿用[横向余量](../conductance/excess.md#每条迹的两个单位)的 $D_\gamma,F_\gamma,\mathbb E_*$ 和先体积后场的极限次序。

## 结论

给定重数和场端标号表 $n$，在一层配对 $D$ 以外独立选取场端标号的任意完全匹配 $A$。可由 $n$ 确定，也可用条件独立的另一层配对。把两份端点匹配合并成交替圈，圈长 $k(\gamma)$ 按其中的 $D$ 迹数目计。按[真实交点](../conductance/contact.md#交点上的两次配对)取两条不同 $D$ 开迹 $\gamma,\eta$，即以 $I_{\gamma\eta}=\sum_x R_{\gamma,x}R_{\eta,x}$ 为权对有序对求和，除以 $VU_V^2$。将 $\gamma,\eta$ 对应的两条 $D$ 匹配边去掉，涉及的圈断成两条弧，按所含 $A$ 边条数记长 $d_1,d_2$。若原在两个不同圈上，两弧长度就是两个原圈长。若原在同一圈上，两弧长度之和是该圈长。则对每个固定正整数 $K$，
$$
    \boxed{\quad
      \frac{1}{VU_V^2}
        E\sum_{\gamma\ne\eta} I_{\gamma\eta}
                     \mathbf1_{\min(d_1,d_2)\le K}
                          \longrightarrow0 .
    \quad}                                                         \tag{1}
$$
对 $A$ 的上述选择一致。不需预先限制交替圈总数。尤其
$$
              \mathbb E_* F_\gamma\mathbf1_{k(\gamma)\le K}
                              \longrightarrow0 .                   \tag{2}
$$
这把[同终点消失](../conductance/alternate.md)中长度一的情形推进到任意固定长度。

## 先补成一个圈

按[小盒内两迹乘积](../conductance/block.md#齐次场)分盒，边长 $s$，放大三倍的盒记 $C$。固定小 $t>0$。在所标位置 $x$ 拆开两段，要求四条分支各自在 $C$ 中不含 $x$ 的时间至少为 $t s^3 m^2$。此要求在三种补法下都相同。按[每条分支的下尾 (1)](../conductance/branch.md#实际交点的每一条分支都有时间下尾)，不符合者在 (1) 的单位中上极限随 $t\downarrow0$ 趋零。

拆开以后，四个末端的标号不变。$A$ 及其余 $D$ 匹配边给出的两条弧也不变。三种补法恰有两种将两弧合并成一个圈。按[交点补配](../conductance/contact.md#交点上的两次配对)，三种补法的总权相同。因为 $A$ 在重数给定后独立于 $D$，补配时可以保留 $A$。因此在满足分支时间要求的部分，(1) 分子至多是再要求两条 $D$ 迹在同一圈上的相应分子的 $3/2$ 倍。保留的两迹在该圈上有一个方向的距离至多为 $K$，且各自在 $C$ 有足够时间。

## 按圈距离的行和

令 $B_{\gamma\eta}$ 为两条不同的 $D$ 迹在同一圈、某个方向的弧长至多 $K$ 的指示，其余置零。任何完整图中各行和至多 $2K$。这个矩阵可以依赖于已补回的 $D$ 匹配，故在这里才对其作行和估计。

记未放大盒上的交点总权为 $S$。舍去 $S>H s^3 b_s^2$ 的盒，在 (1) 的单位中损失至多 $O(H^{-1})$，由[局部矩](../conductance/square.md#小盒内的相遇质量)。在其余盒内，任一对的交点权至多为 $H s^3 b_s^2$，分支时间要求的指示至多为
$$
      \frac{r_\gamma(C)r_\eta(C)}{(t s^3m^2)^2},
      \qquad r_\gamma(C)=\sum_{i\in C} R_{\gamma,i}.
$$
因而对所有盒求和后，用 Cauchy 得
$$
 \begin{aligned}
 E\sum_{\gamma\ne\eta} B_{\gamma\eta}\sum_C r_\gamma(C)r_\eta(C)
       &\le (2K\,EN\,Q^*)^{1/2},\\
 Q^*&=E\sum_{\gamma\ne\eta}
                 \left(\sum_C r_\gamma(C)r_\eta(C)\right)^2,
 \end{aligned}
$$
其中 $EN=Vh m_V$。用[同盒平方和 (3)](../conductance/block.md#齐次场)，(1) 左侧的上界在损失以外至多为
$$
        C H t^{-2}\sqrt{K(q+e_h)},\qquad
             e_h=\frac{\sum_x K_h(0,x)^2}{m^2\chi}\to0 .
$$
先过体积与场的上极限，再送 $H\to\infty,\ t\downarrow0$ 即得 (1)。式 (2) 直接按交点权求和。上述估计也允许 $K=K(h)$ 满足 $K(q+e_h)\to0$。

## 端色和时间

真正取第二层的独立配对为 $A$。由[端色公式 (3)](matching.md#端色矩阵)，对固定 $|r|<1$，
$$
     \frac{E\sum_{\gamma\ne\eta}I_{\gamma\eta}
            [1-c_r(\{\gamma,\eta\})]}{V U_V^2}
                    \longrightarrow0 .                             \tag{3}
$$
事实上两弧都长于 $K$ 时方括号至多为 $4|r|^{2K}$，其它情形用 (1)。还可令 $|r|\uparrow1$ 且 $(1-|r|)/(q+e_h)\to\infty$，选择 $K$ 满足 $K(q+e_h)\to0$ 和 $(1-|r|)K\to\infty$ 即可。

同样的消失对普通时间一般无法从 (1) 得到。若 $hM'(h)/m\to a>0$，由[重复终点下的时间 (3)](../antibubble/exponential.md#开迹律)，
$$
   \liminf\mathbb E_* D_\gamma\mathbf1_{k(\gamma)=1}
                    \ge a+(1-a)\log(1-a)>0 .
$$
因此所需的时间与交点比较，已经可以针对在每个固定圈长之内的时间来做。式 (3) 只控制未改权图中的系数，不给[异强场 (4)](matching.md#一枚标记)中的改权期望。
