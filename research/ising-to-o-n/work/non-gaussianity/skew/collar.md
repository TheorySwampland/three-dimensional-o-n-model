# 两枚互离远星时，四阶修正的对角跳跃只能发生在更小的尺度

**研究推导，待复核。** 沿用[真点角差](orbit.md#结论)的三维最近邻铁磁球面、固定有限整数 $N\ge2$、偶周期磁化率端点和零场平移不变态。先送热力学极限。两枚远窗 $B,C$ 的势 $F,H$ **在同一远半空间且相互保持正距离**。这也容许两枚非负非零势。第一段不用 W。

## 从格点到固定宽度

采用该页 $R,g,m,L$，$0<\lambda<1/16$，记两枚普通内腿到两枚星的四阶累积量为 $K(x,y)$，对内腿的一般窗按双线性写 $K(p,q)$。固定充分小 $\delta>0$，最大窗
$$
        P=\delta_0-L[K_{\rm G}\chi_{\delta R}]
$$
用[局部截断](orbit.md#一组局部窗)的格点 Green 核及光滑立方对称截断。可令 $P$ 的支撑离两枚外势仍有正比例间隙。在原点附近小盒内，$d=1+|x-y|\le c'R$，则对任意 $\epsilon>0$，
$$
  \boxed{\qquad
          |K(x,y)-K(P^x,P^y)|
            \lesssim_\epsilon m^{5/4-\epsilon}g^2
                                      (R/d)^{1/2+\lambda}.
          \qquad}                                                    \tag{1}
$$
特别 (1) 允许 $x=y$，但在此处的误差可大于待比较的量。

取 $x$ 为内词的中心，在[局部窗分解](orbit.md#一组局部窗)中从 $t\asymp d$ 到 $\delta R$ 逐档放大，可用相差固定倍率的长度作末步。若 $d$ 有界，起步用自旋有界性，包含两点重合。对该页每步的中心化词 $Z_u$，在距它 $cR$ 级的中间坐标面上传递后有
$$
              \|Z_u\|_{\rm refl}
                  \lesssim (u/R)^{1/2}\sqrt{m_u}\,g_u .
$$
这次不用角差，只用[六面传递 (1)](../../continuity/prediction.md#结论)。对外词 $Z={:}s_B^d s_C^e{:}$，其中上标为颜色，令它在同一中间面反射。则
$$
                  \|Z\|_{\rm refl}
                       \lesssim_\epsilon m^{3/4-\epsilon}g .
$$
确实反射平方中的四份势支撑两两相距至少 $c''R$，把 Laplace 差分都移到真点上用[四星 (1)](peel.md#结论)，两种跨面纯二点积各至多 $C m^2 g^2$。故按反射 Cauchy 和[相对单位](surface.md#结论)，
$$
         |\langle Z_u Z\rangle|
              \lesssim_\epsilon
                    m^{5/4-\epsilon}g^2(R/u)^{1/2+\lambda}.
$$
求和到底 $d$，最后只须扣去真点与最大窗的两点乘积差。每一个相关二点都是 $O(mg)$，由[单 Laplace (1)](../plateau/mono.md#结论)即得。于是有 (1)。

设 $p_t,q_t$ 支在原点附近 $O(t)$，质量一、总绝对量有界。$1\le t\le c'R$。若其中至少一枚满足
$$
            \sum_{|y-x|\le r}|p_t(y)|\le C(r/t)^\gamma
                   \quad (1\le r\le t),\qquad \gamma>1/2+\lambda ,
$$
则
$$
   \boxed{\qquad
     |K(p_t,q_t)-K(P,P)|
            \lesssim_\epsilon mg^2
               \left[t/R+m^{1/4-\epsilon}(R/t)^{1/2+\lambda}\right].
           \qquad}                                                   \tag{2}
$$
同样适用于两枚真点互距 $\asymp t$。确实对 (1) 按距离求和即够，把两份 $P$ 的平移改回原处时，按[体积窗界](../summable/average.md#两对变量的正性)并用最大窗一阶格差分，每份只花 $O(mg^2 t/R)$。若中心偏移距离为 $o(R)$，也可以把两个最大窗同时移回原处，第一项改为最大偏移除以 $R$。

## 缩窗的尺度平均

取[平滑选择的相对四阶平均](../plateau/self.md#平滑选择尺度)的 W、区间、权、共同子列及 $J$。沿用[标量跳跃](../plateau/jump.md#三种插入)的规范，这里连续尺度写 $s\in[2^j,2^{j+1})$，$m=m_j$。在上面的格点界中可以用 $s$ 代 $R$，$g=M_j/s$，常数相同。两份内窗用 $\sqrt{s/M_j}\,s_{p_t}^a$、$\sqrt{s/M_j}\,s_{q_t}^a$，两份远星用该页 $Y_s^b(F),Y_s^b(H)$。要求两份内窗满足 (2) 的条件，允许使用两枚相距 $\asymp t$ 的真点。中心相对位置趋于原点，且在取权尺度上
$$
        t/s\longrightarrow0,\qquad t/s\ge m_j^\alpha,\qquad
                  0<\alpha<\frac1{2+4\lambda} .
$$
收敛及窗界都按这些尺度一致，窗和 $t$ 可随 $s$ 确定性选择。对此记 $\mathcal K_I(p_t,q_t;F,H)$ 为四阶累积量乘 $w_j$ 后按 $J^{-1}ds/s$ 的色迹平均。则
$$
    \boxed{\qquad
       \lim_I\mathcal K_I(p_t,q_t;F,H)
        =2c_N\iint F(x)P_0(x)\,|x-y|^{-4}\,H(y)P_0(y)\,dx\,dy ,
       \qquad P_0(x)=\frac1{4\pi|x|}.
      \qquad}                                                       \tag{3}
$$
特别取两枚非负非零远势，右端严格正，真正同点给出的极限却为零。

先用 (2)，取 $\epsilon>0$ 使 $\alpha(1/2+\lambda)<1/4-\epsilon$。则定标误差为 $o(m_j)$ 一致，求和为 $o(J)$。为核对最大窗的连续极限，可直接用格点分部。记 $\psi_s=K_{\rm G}\chi_{\delta s}$，则在 $P=\delta_0-L\psi_s$ 中，$\delta_0$ 的奇性精确抵消，只剩离开原点的过渡带。格点 Green 核的正比例环带缩放及各阶差分收敛到 $P_0$ 及导数。零阶见[镜面 Green 近似](product.md#镜面上的线性读数)，高阶由[核差分界](chart.md#单个切口)在环带上用差商的紧性与分部即可。故 $s^3 P$ 一致逼近固定光滑紧支母窗 $p=\delta_0+\Delta(P_0\chi_\delta)$。这里 $\chi_\delta(x)=\chi(x/\delta)$，$P_0*p=P_0(1-\chi_\delta)$。最后用[平滑取点 (2)](../plateau/jump.md#平滑取点)，两枚远势互离使含 $F H$ 的一项为零，另两项中 $P_0*p$ 在远势支撑上恰为 $P_0$，得到 (3)。

本页只把对角比较推进到半径比接近 $m_j^{1/2}$ 的缩窗，并未控制更小的全部尺度。
