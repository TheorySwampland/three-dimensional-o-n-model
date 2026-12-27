# 零磁化线的被动场边界下幂可取任意大于 64/71 的指数

研究推导，待复核。三维最近邻，$N=3,4$。用[无序带](geometric.md)的 $S,L_*,Q_h(\kappa)$，设 $\kappa$ 为固定正紧段中任一 $m_*(\kappa)=0$ 的各向同性点。每取 $64/71<\alpha<1$，都有
$$
   \boxed{\qquad
            Q_h(\kappa)\ \ge\ c_\alpha h^\alpha
                     \qquad(0<h\le1).
          \qquad}                                                   \tag{1}
$$
常数与零磁化点无关，既不要求该点不可和，也不假设任何弱易面有序。对所有 $0\le q\le c_\alpha h^\alpha$，还有某个 $\epsilon=\epsilon(\alpha)>0$ 使
$$
                \chi_q/S=1+O_\alpha(h^\epsilon),\qquad
              M_q/M_0=1+O_\alpha(h^\epsilon)
$$
按周期上下极限均成立。若先固定小 $q$，$h=C_\alpha q^{1/\alpha}$ 是使实际活动磁化为零的一种选择。

确实，设 $A(h)=E_0[Z_0^2-X_0^2]$，则 $\sqrt{S L_*}\asymp\sqrt{A(h)}/h$。由[联合场界 (2)](../anisotropy/combine.md)有
$$
                   A(h)\le C_d h^{4/(d+1)},\qquad d>135/7 .
$$
取 $d$ 使 $\alpha>(d-1)/(d+1)$，用 $S\le1/h$ 将[真实相界 (2)](geometric.md)中的对数损失吸收到指数差，得到 (1)。同一处的相对误差至多 $C q L_*\lesssim q\sqrt{S L_*}\lesssim_\alpha h^{\alpha-(d-1)/(d+1)}$，给出后两式。在充分大周期取有限图结论时可将常数 $c_\alpha$ 再缩小一半。

在[退序的对数积分检验](gate.md#两段不同的检验)，若 $m_*(a)>0=m_*(b)$，因 $Q_h(a)=O_a(h)$，故该处 (3) 可改成
$$
               \liminf_{h\downarrow0}\frac{\mathcal P_h[a,b]}{\log(1/h)}
                                        \ge 7/71 .
$$
先按任一 $\alpha>64/71$ 取下极限，再送 $\alpha\downarrow64/71$。这里没有在 (1) 直接使用端点 $\alpha=64/71$。
