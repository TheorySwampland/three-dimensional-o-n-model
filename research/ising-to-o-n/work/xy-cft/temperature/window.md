# 升温中带两侧的真磁窗

**原格推导，待复核。** 取每单位物理长度 $N$ 步，$z_x=e^{\mathrm i\theta_x}$。令 $a_l^2=P_c(z_0\overline{z_{le_1}})$，$P_c$ 为临界全格自由律。沿用[四荷两端体窗](../flux/fourth.md#四条穿越在两端的质量)，
$$
       D_{\lambda,N}=\{x:\lambda N/2\le |x|_\infty\le 2\lambda N\},
 \qquad M_{\lambda,N}=
      \frac{\sum_{x\in D_{\lambda,N}}z_x}
            {(\lambda N)^3 a_{\lfloor\lambda N\rfloor}}.
$$

## 逐格归一

对任一零场自由删弱图 $P_H$，所有 $l=\lfloor\lambda N\rfloor\ge2$ 均有
$$
                P_H|M_{\lambda,N}|^8\le C .                      \tag{1}
$$
确实展开为两分量的实八次矩，用[配对上盖](../../os/cluster.md#结论)并将各二点按 Ginibre 补至 $P_c$。设 $X_r=\sum_{x\in Q_r}P_c(z_0\bar z_x)$，每个配对给出的总和至多
$$
           C\big((\lambda N)^3 X_{\lceil4\lambda N\rceil}\big)^4
              \le C'(\lambda N)^{24} a_l^8
$$
由[磁尺度 (1)](../aperture/kernel.md)。这里可用轴向单调性 $a_{\lceil4\lambda N\rceil}\le a_l$。这给 (1)，常数与 $\lambda$ 无关。

在[热环](belt.md#原端与接线端)上，若 $2tN<R$ 且 $KR<N/2$，两磁窗分属 $A,C$。由 (1)、权四转角比较及正 Fourier 展开，
$$
 0\le P_H[M_{t,N}^4\overline{M_{1,N}}^{\,4}]
      \le C\,\tau_{R,K}^{[4]}(b)
      \le C\,\tau_{R,K}(b)^4
      \le C' k_K^4 e^{-4(K-21)R m_{\rm ax}(b)} .                  \tag{2}
$$
原图中的端窗用本端临界磁单位。尤其在小 $t$ 时 (2) 不多付磁单位比，也不把原图中的磁化以接线后的点值代替。

## 单荷给出的统一下界

固定任一磁聚点 $Q$ 及其一非零物理荷 $\chi$。设其底能 $d=d_\chi<6\gamma$，$\gamma>1/2$ 取[两色多簇幂](../risk/bands.md)。按[中带删弱 Fl12](../flux/weaken.md#结论)选固定整数 $B>8$。每个固定 $K\ge256$ 取
$$
          h=(8BK)^{-1},\quad R=\lfloor hN\rfloor,\qquad
          t=(32B)^{-3}/K .
$$
于是对充分大 $N$，两端满足 (2) 的几何要求，并有
$$
            4Bt < 2R/N\le (K-1)R/N < 1/(4B).
$$
取[共同热单位](unit.md#逐聚点结论) $T_N=N^3p_N\to\infty$，给任意有界 $q_N\ge0$ 写
$$
         \beta_N(q_N)=\beta_\chi-q_N/T_N .
$$
只在 $\mathcal B_{R,K}$ 上用 $b=\beta_N(q_N)$。这是[紧支温表](../dose/unit.md#记号) $-q_N\mathbf 1_{\mathcal B_{R,K}}$，保持两侧的完整格盒。沿给出 $Q$ 的格距极限，由[有限剂量的单端消失 Do3 (2)](../dose/wall.md#内外两种壁)和 Fl12 有
$$
              c\, t^d
                 \le\liminf_N P_H[M_{t,N}^4\overline{M_{1,N}}^{\,4}].
                                                                    \tag{3}
$$
这里也可只假定按 Fl12 各辅助极限的次序有 $P_H F_{t/(4B)}\to0$。常数 $c>0$ 与 $K$ 和剂量上界无关。先固定 $K$ 和有限剂量段，取格距极限，不对随 $N$ 发散的剂量作此断言。

这里从一份物理荷所在的自由超滤到 (3) 的普通下极限可作如下处理。取 $L\ge\sup_N q_N$ 固定，先在同一整片中带将每条边都降到 $\beta_N(L)$。按 Ginibre，这只降低左、右磁窗的四次配对。这个固定温表有体元极限，分段边界零体积。由[紧支热表](../dose/table.md)在原 $Q$ 列上的极限，(3) 的右侧对于这次统一删弱有普通极限。磁体窗可先平滑，靠近对角及边界的误差由临界 Wick 配对、增边和 (1) 一致消去，$a_{\lfloor\lambda N\rfloor}/v_N$ 在固定倍率上有同一正极限。故只须在该荷的实现超滤上用 Fl12 和 Do3 取下盖。无需别的超滤上有同一个荷或同一份外壁函数。逐边剂量变动时同样取整片最弱图。


合并 (2)–(3)，存在仅依赖这份聚点与荷的 $c_\chi,C_\chi>0$ 使
$$
 \boxed{\begin{aligned}
    \liminf_N \tau_{R,K}^{[4]}(\beta_N(q_N))&\ge c_\chi K^{-d},\\
    \liminf_N \tau_{R,K}(\beta_N(q_N))&\ge c_\chi^{1/4}K^{-d/4},\\
    \limsup_N N m_{\rm ax}(\beta_N(q_N))&
       \le \frac{C_\chi+4\log k_K+d\log K}{4(K-21)h}.
       \end{aligned}}                                             \tag{4}
$$
即使只用一个固定 $K$，第三行对**每一个有限剂量**给出相同的上盖。前两行对温表还可逐边变化，只要本身的每边剂量一致有界且非负，接线读数取相应的图。后一推广只用 (2) 中的前两项上界与 (3)。
