# 低速窗口中联合原函数的真实一步误差

**原格研究推导，待复核。** C198 取 [C176](mask.md#同一个细层的参数) 的窗口。$w_i=o(a^2)$，$a=|e_i|=d^{\gamma+o(1)}$，各固定倍数 $\log(\mathrm e/d)$ 步内的活动可比。$Z=Z_t^0$，$h=h(Z)$，$\mathcal T=\mathcal T(Z)$，$D=D_*(t)$。用 [C197](tilt.md#结论) 的 $\widehat x,U_\ell$，以及 [C141](smooth.md#结论) 的 $\bar e_i$、[C184](energy.md#结论) 的 $K,J$ 和 $E_{{\rm x},i}$。$\ell$ 为报告的对数步长。

## 结论

定义
$$
    \widehat e_i=\bar e_i-P_{\rm x} K_{t_i}(h_i,h_i),
       \qquad
    \mathcal E_i^+=\ell^{-1} U_\ell(\widehat x_i)+E_{{\rm x},i}.
$$
在所用窗口上，对某个共同固定 $\delta>0$，有
$$
 \boxed{\begin{aligned}
    |\mathcal E_i^+|&\le C a^{2+\delta},\\
    \Delta\mathcal E_i^+
       &=\int_{t_i}^{t_{i+1}} |V|^2\,dt+
           o(w_i^2)+O(a^{2+\delta}w_i)+\mathrm{tail}_i .
 \end{aligned}}                                                     \tag{1}
$$
并有 $|\widehat e_i-e_i|\le C a^2$，$|\widehat x_i-x_i^\sharp|\le C a^2$，及
$$
 \boxed{\begin{aligned}
        \widehat e_{i+1}-\widehat e_i
                       &=\ell V_{{\rm x},i}+o(w_i)+\mathrm{tail}_i,\\
       \Lambda_i(\widehat x_{i+1}-\widehat x_i)
                       &=\ell V_{{\rm m},i}+o(w_i)+\mathrm{tail}_i,\\
        V_{{\rm x},i}
           &=-P_{\rm x}\big(D_i\widehat e_i+
                 \tfrac12\mathcal T_i(\widehat e_i,\widehat e_i)\big)
                     +o(w_i)+O(a^{2+\delta})+\mathrm{tail}_i ,\\
        V_{{\rm m},i}
           &=R_\ell(D_{{\rm m},i})^{-1}\Lambda_i\widetilde F(\widehat x_i)
              +\tfrac12 P_{\rm m}\mathcal T_i(\widehat e_i,\widehat e_i)
                     +O(a^{2+\delta})+\mathrm{tail}_i .
 \end{aligned}}                                                     \tag{2}
$$
特别有某个 $c>0$ 使
$$
      \Delta\mathcal E_i^+\ge c w_i^2-C a^{4+2\delta}
                                                    -|\mathrm{tail}_i| .
                                                                    \tag{3}
$$
在 $a^{2+\delta}=o(w_i)$ 时得到相对的正增量，仍允许 $w_i=o(a^2)$。后者单独不保证 (3) 右边为正。

## 对两份势作和

按 C197 和 C184，磁、非磁两侧的有效耦合项分别为
$$
          -\tfrac12\mathcal T(V_{\rm m},h,h),\qquad
          +\tfrac12\mathcal T(V_{\rm m},h,h).
$$
两边用同一实际单位及同一 $h$，故准确相消。非磁侧的倾斜项仍保留在 $E_{{\rm x},i}$ 内，其明式为
$$
   -\langle h_i-\widehat e_i+\tfrac12 J_{t_i}(h_i,h_i),V_i\rangle .
$$
没有对 $h_i-\widehat e_i$ 的位置误差直接求差。原函数上盖由 $|f(\widehat x_i)|=O(a^2)$ 和 $|E_{{\rm x},i}|\le C a^3$ 得到，可取 $\delta<1$。两份增量给 (1)。沿一步 $V=V_i+o(w_i)$，$w_i\asymp |V_i|+\sigma_i$，指数尾按 [C141](smooth.md) 计。用 Young 不等式即得 (3)。

位置增量由 C141 和 C197 得到，$K_t(h,h)$ 的导数 $O(a w)+\mathrm{tail}$。由 [C184 (2)](energy.md#壳上读数的输出端)，$e_i-\bar e_i$ 可略至 $O(a^{2+\delta})$。把 $e_i$ 换成 $\widehat e_i$ 后，$P_{\rm x}D_i K_{t_i}$ 抵消，$P_{\rm m}K_{t_i}$ 留下的项多一份交叉块 $O(a)$。$h_i-e_i=O(a^{2-\epsilon})$，故二次项中换标号只付 $O(a^{3-\epsilon})$。这证得非磁方程，磁方程直接用 C197。以上并未把实际三点同基点三点的差记作 $a$ 的幂。
