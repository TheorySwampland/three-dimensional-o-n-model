# 实际升温列中整根自由柱的磁荷检出

**条件定理，研究推导待复核。** 取[临界一次取等传递](../radial/purity.md)的升温输入。三维最近邻自由 XY，$\beta_c=\beta_\chi$，临界标准柱曲率一致有界，[热尺度条件](block.md)中 $d_0<2,\ \Delta_*<1$，$0\le\beta_c-b_R\le C/T_R$。要求同列的临界共形磁场及一次流投影取等，由维数二磁初级实现原流，细节同[临界整层荷](wall.md#结论与全格输入)。仍用临界磁单位。取同列实际磁流极限及真实质量 $R m_{\rm ax}(b_R)\to\mu<\infty$。

则每个固定 $K$ 上任一柱内磁极限都满足[整层荷的算子范数逼近 (1)](wall.md#结论与全格输入)和[逐荷真能量等号 (1)](ladder.md#去掉最外层硬角)。因而每个 $b\ge0$ 的[固定面密度宽板费用](planar.md)恰为 $I(b)=G^*(b)$，即
$$
   \boxed{\quad
       \lim_{A\to\infty}\limsup_{L\to\infty}
                        \frac{-\log C_{L,A}}{A^2L^3}
       =\lim_{A\to\infty}\liminf_{L\to\infty}
                        \frac{-\log C_{L,A}}{A^2L^3}
       = I(b).
   \quad}                                                           \tag{1}
$$
这里先在 $b_R$ 取连续极限，$\mu$ 允许为零。不要求热态共形或 $I$ 可微。若所用热尺度允许沿移动剂量共同收敛，该结论可以逐个移动剂量列使用。

## 反射误差传到所有固定壳

只需证明[整壳误差 (3)](wall.md#单点误差的整壳估计)。记
$$
       D_{R,u}=R^2 j_0^{b_R}-J_{u,0}^R,
$$
其中 $J_{u,0}^R$ 为[热磁多项式 (2)](../radial/purity.md#固定磁腿数的任意精度制备)的原格实现，取该文 (5) 中已经固定的指标。$m_r,t_l$ 的定义与临界整层荷相同，均改用实际 $b_R$。

[单镜传整壳 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)在这类齐次原格上常数一致。说明这一应用。该证明的固定比例曲率和细管删边只用相对角曲率的上界，均由全格本温补边至临界及临界小接线幂给出。真空平移和反射 Cauchy 仍用本温，切向移动的[谱锥](../../../ising-to-o-n/work/ward/flux/cone.md)与温度无关。六臂的分离切口、有限个删边组和核的 Hilbert–Schmidt 界只依赖这些常数，余下是对任意序列的正规族取限及反证。因此允许中途选出的最坏间距处于任意半径，也无需令该处对应的逆温固定。

置 $r=\lceil2uR\rceil$，则
$$
       \limsup_R m_r(D_{R,u})\le C u^{-2},\qquad
       \limsup_R\ \max_{2r\le l\le dR}
                             t_l(D_{R,u})\le C u^{-2}.             \tag{2}
$$
磁多项式项用临界同色 Wick 上盖及临界盒和。实际单键的 $t_l$ 由反射范数单调和[以 $l$ 为格距单位的分离流界](../insertion/chart.md)至多 $C(R/l)^2$。原格在任意单位的紧性和统一界只用同一个[临界标准柱给的全阶流窗界](../insertion/torus.md)。将单镜传整壳式单独用到不加标度的本温单键，取指数三和源半径二，就得 $m_r(j_0^{b_R})\le C r^{-2}$，证明 (2)。

还需要一条在移动的小高度上可用的误差。按[热反射差的质量测度 (7)–(8)](../radial/purity.md#从热隙尺度传递到固定高度)，有固定的 $a>1,\varepsilon>0$，使 $u=s^{1+\varepsilon}$ 时，热连续极限中两份正质量测度满足
$$
                     (\sigma_u+\lambda_u)([0,1/s])
                                                   \le C s^{a-1}.
$$
固定 $0<\kappa<\min(1,(a-1)/3)$。当 $s^\kappa\le t\le d$ 时，低质量部分的反射平方范数至多为 $C t^{-3}s^{a-1}$。确实在每个质量面上，时间分量权由 $E^2$ 控制，换变量 $E=\sqrt{m^2+|\mathbf p|^2}$ 后至多付 $C\int_0^\infty E^2 e^{-2tE}dE$。其余质量都有 $E\ge1/s$，先把一半时间留给 (2)，再用指数尾。固定 $s$ 先送格距，反射核在该分离紧段上一致收敛，得到
$$
        \limsup_R\ \max_{s^\kappa R\le l\le dR}t_l(D_{R,u})^2
                \le C s^{a-1-3\kappa}+C u^{-4}e^{-s^{\kappa-1}}
                               \longrightarrow0 .                  \tag{3}
$$
单用固定高度的反射收敛在这里不足，因单镜估计还对较小间距取最大值。

取任意固定 $d>0$，以 $L=\lfloor dR\rfloor$ 和 $\alpha>2(1+\varepsilon)/\kappa$ 使用单镜传整壳。第一项和 $2r\le l\le s^\kappa R$ 的项由 (2) 共至多付 $C_{d,\alpha}s^{\alpha\kappa}u^{-2}\to0$，其余由 (3) 消失。故
$$
             \lim_{u\downarrow0}\limsup_R
                            m_{\lfloor dR\rfloor}(D_{R,u})=0 .
$$

## 接续

[柱内传递、消去侧壁与总荷](wall.md#从真壳到柱内算子)余下各步只用本温正传递及补边到临界的曲率和周期净流方差上盖。物理正磁场的板上界也成立，因当温盒和不超过临界盒和。[共同制备](ladder.md#同时下降一层)全在本温自由图中完成。由[真实升温的短距保留](hot.md#小窗定量稳定性)，全格热磁二点非退化，故[可见谱底](visible.md)适用。这就证明 (1)。若取 $q=1$ 再送柱宽，或用 (1) 的右导数，即重得 $M=\mu$。本文未将侧壁净流的周期估计延至 $b_R>\beta_c$。
