# 一份正缩放质量排除全部三次非磁正底

**研究推导，待复核。** 仍用 $T_N=N^3p_N,\ \beta_N(q)=\beta_\chi-q/T_N$。每一份磁聚点 $Q$ 的 $e=e(Q)<11/4$，写 $y=3-e$。$M_{\Phi_q}$ 表[齐次升温磁场](../dose/whole.md#共同极限)在剂量 $q\ge0$ 的可见单磁谱底。

## 结论

对每一份 $Q$，有
$$
 \boxed{\qquad
    (\exists q>0,\ M_{\Phi_q}>0)
        \quad\Longrightarrow\quad
      \forall \chi\ne 1,\quad d_\chi(Q)\ge6\gamma>3
        \quad\Longrightarrow\quad W .
       \qquad}                                                      \tag{1}
$$
更直接地，有如下只需一列原格数据的充分条件，
$$
   \boxed{\qquad
     \exists L\in(0,\infty),\quad
         \limsup_{N\to\infty} N m_{\rm ax}(\beta_N(L))>0
                       \quad\Longrightarrow\quad W .
        \qquad}                                                     \tag{2}
$$
这里的 $W$ 指临界自由磁场按方差单位在全格距上有同一非零极限。逆否地，若 $W$ 失败，则在**整个格距轴**上每个固定 $L<\infty$ 均有
$$
            \sup_{0\le q\le L}N m_{\rm ax}(\beta_N(q))\to0 .
                                                                    \tag{3}
$$
在每份聚点上，齐次升温的每个有限正剂量有无限磁化率，且在 $x\ge1,\ 0\le q\le L$ 有 $G_q(xe_1)\ge c_{Q,L}(1+x)^{-2}$，两种流读数的可见谱底也为零。未在此排除这种分支。

## 两个极限的次序

若有 $\chi\ne1$ 满足 $d_\chi<6\gamma$，在[真磁窗 (4)](window.md#单荷给出的统一下界)固定 $K=256$。沿该份聚点对每个固定 $q>0$ 都有
$$
          \limsup_N N m_{\rm ax}(\beta_N(q))\le C(Q,\chi)
$$
而右侧与 $q$ 无关。由[实际质量 Do6 (1)](../dose/mass.md#结论)，左侧等于 $M_{\Phi_q}=M_Q q^{1/y}$。现在才令 $q\to\infty$，得 $M_Q=0$。反之若某剂量可见正谱底，就排除了这份聚点中每个这样的荷。用[一个聚点的选择定理](../arrival/select.md#结论)即得 (1)。

(2) 中先取相应子列及其磁聚点，用 Do6 知在此聚点 $M_{\Phi_L}>0$，再用 (1)。末尾各项由逆否、质量对剂量的单调性和 Do6。这里只用到了沿单份聚点的共同热单位与剂量伸缩，没有比较两个聚点的指数。

## 不用可见谱识别的变式

(2) 也可不经 Do6。设 $W$ 失败，选定一条临界磁聚点列及其聚点 $Q$。由选择定理，$Q$ 有一份 $d_\chi=3$ 的非磁正底。取固定整数 $a\ge1$，用 $N'=aN$ 作每单位长度的格步数。由[每份聚点不动](../equator/global.md#结论)，新列仍给出 $Q$。同一份正底、同一份端窗常数可以用在这里。具体地可保留原格列及其极限的取法，在 Fl12 的证明中把全部物理位置和半径乘 $a$，在各自新半径按磁单位归一化。[端段两处质量](../flux/mass.md#同一批簇在两段同时计数)中的 $B,b$ 同时适用于每个固定半径，删边比较只付固定倍率。下界的半径比 $(s/T)^d$ 不变。Do3 中各壁及温表的支撑也作同一变换，仍保持所需的正距。因而 (4) 的上盖与 $a$ 无关。

对有界 $q_N\ge0$，同一个温度可写成
$$
         \beta_N(q_N)=\beta_{N'}(q'_{N'}),
                   \qquad q'_{N'}=q_N T_{N'}/T_N .
$$
按[固定倍率比较](unit.md#逐聚点结论)，对每个固定 $a$，新剂量仍有界。故 $a\limsup_N N m_{\rm ax}(\beta_N(q_N))\le C(Q,\chi)$。令 $a$ 无界即得零，再用聚点紧性即得 (3)。

同一换元取 $a=8BK$ 恰使 $R=N$。用[真磁窗 (4)](window.md#单荷给出的统一下界)的前两行，即使不假定 $W$ 失败，只要 $Q$ 上有 $d_\chi<6\gamma$，沿该列每个固定 $K\ge256$ 及有界 $q_N\ge0$ 都有
$$
       \liminf_N\tau_{N,K}^{[4]}(\beta_N(q_N))\ge c_\chi K^{-d_\chi},
       \qquad
       \liminf_N\tau_{N,K}(\beta_N(q_N))\ge c_\chi^{1/4} K^{-d_\chi/4}.
                                                                    \tag{4}
$$
这里第一项是有限闭带的接线四次谐波。第二项在 $d_\chi=3$ 时给 $K^{-3/4}$，比仅由缩放质量为零并用[原格串联下界](belt.md#原端与接线端)得到的 $K^{-2}$ 更大。
