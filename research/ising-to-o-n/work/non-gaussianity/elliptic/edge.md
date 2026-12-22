# 同一旋转控制所有弱外腿

**研究推导，待复核。** 用[真实横色](space.md)的有限图和全部 $Y$。先取 $f$ 在每点严格正，图上无关紧要的小权最后可以送零。任取该文给出的光滑梯度场序列 $c$，使 $m\to V_0$ 于二阶均方。对非负窗 $u,v$ 写
$$
 \begin{aligned}
   G(u,v)&=\mathbb E X_u X_v,\qquad r_i^u=\widehat{X_iX_u},\\
   m_u&=(r^u)^\top\ell - Y_{uc},\\
   Q^{uv}_{ij}&=\tfrac12\widehat{(X_u Z_v+X_v Z_u)X_i Z_j},\qquad
      C^{uv}=\tfrac12(r^u(r^v)^\top+r^v(r^u)^\top)-Q^{uv},\\
   d_{uv}&=G(u,f)G(v,f)-\mathbb E f^\top Q^{uv} f .
 \end{aligned}
$$
$u,v$ 只改变端窗，$\ell$ 和 $c$ 仍使用原来的 $f$。例如 $m_f=m$，$d_{ff}=\delta$。记
$$
 \begin{aligned}
   \mathcal B_{uv}(c)={}&
       \ell^\top C^{uv}\ell
       +\tfrac12\sum_i(u_i r_i^v+v_i r_i^u)c_i^2\\
       &+\sum_{i<j} K_{ij}Q^{uv}_{ij}(c_i-c_j)^2
          +\sum_{ij}Q^{uv}_{ij}(\partial_i c_j)^2 .
 \end{aligned}
$$

## 逐对非负

对每个 $u,v\ge0$，$\mathcal B_{uv}$ 右边四项分别非负。后三项由条件角图的零场配对。第一项需要任意带号的 $\ell$。在给定 $Y$ 后的球面图中加实源 $t X_\ell$。此时 $Z$ 是空轴，由[实向量协方差界 (1)](../../continuity/real-wick.md#被标记的一条路)，
$$
     \langle Z_u Z_v\rangle_t-
                   \operatorname{Cov}_t(X_u,X_v)\ge0 .
$$
在零场等号成立，二阶系数正是 $\ell^\top C^{uv}\ell$。这里允许 $\ell$ 依赖全部 $Y$。同一论证也给 $d_{uv}\ge0$。$C^{uv}$ 作为 $i,j$ 矩阵的半正定性并不要求它的每项非负。

对[两次旋转](space.md#两个独立的旋转参数)中的 $MP$ 作端窗极化，源 $f$ 不动，即得
$$
   \mathbb E m_u=G(u,f),\qquad
   \mathbb E\mathcal B_{uv}=d_{uv}+\operatorname{Cov}(m_u,m_v).
                                                                    \tag{1}
$$
确实该文计算中，两个常数项 $V_0^2$ 与 $\mathbb E M^4/3$ 分别来自端窗的一阶项乘积和 $f^\top Q^{uv}f$，都可直接极化。

## 结论

若 $|u|\le f$，则
$$
                  \limsup\operatorname{Var}(m_u)\le\delta .
                                                                    \tag{2}
$$
事实上即使 $u$ 带号仍有 $d_{uu}\ge0$，由[同号两腿型](../spur/mixed.md#同号两腿的双线性型)。故由 (1) 及逐对非负，
$\operatorname{Var}(m_u)\le\mathbb E\mathcal B_{uu}\le\mathbb E\mathcal B_{ff}$。在当前固定有限图上，任意窗 $w$ 放大 $f$ 以后均能盖住，所以 $\operatorname{Var}(m_w)$ 沿逼近序列有界，界不要求与图无关。由此 $\operatorname{Cov}(m_w,m_f)\to0$。代回 (1)，对任意 $w\ge0$ 有
$$
      \boxed{\quad
          \lim\mathbb E\mathcal B_{wf}=d_{wf}
                              \le G(w,f)\sqrt\delta .
               \quad}                                                \tag{3}
$$
末步对 $u,v$ 的同号两腿差 $d_{uv}$ 用 Cauchy，且 $d_{ww}\le G(w,f)^2$。特别 $w$ 可只支撑在一枚任意格点，对同一组梯度场同时成立。

更具体地，令 $\mathbb P_{wf}$ 按给定 $Y$ 后的 $w,f$ 桥取点及全部真实步，和 $Y$ 的零场律相乘后**一并归一**，$G(w,f)>0$。给任意一次已知 $Y$ 的读数，等价于先按原图给桥指定一个未读磁色，再在余量中读取 $Y$，见[链的携带](../amplitude/carry.md#先给普通链指定一个未观测的颜色)。由[沿步的解释](space.md#恒等式)，
$$
   \limsup\mathbb E_{wf}\left[
    c_{\gamma_0}^2+c_{\gamma_{\rm end}}^2+
                      \sum_{\rm step}(c_{\rm in}-c_{\rm out})^2
                \right]\le2\sqrt\delta .                            \tag{4}
$$
当 $w=f$ 时上界是 $2\delta/V_0$。若保留所有点对上的报告导数，还有
$$
       \limsup\mathbb E_{wf}
           \left[\frac{1}{r_{\gamma_0}}
                    \sum_{ij} Q^{\gamma_0 f}_{ij}
                                       (\partial_i c_j)^2\right]
                           \le\sqrt\delta ,
                                                                    \tag{5}
$$
这里 $\gamma_0$ 作上标代表该点的单位窗。确实给定 $Y$，起点质量是 $w_x r_x$，约去 $r_x$ 即得。以同样方式能保留 (3) 中的条件两腿差。

## 只检验振幅和一张有限电网

固定 $f$，设 $L_f$ 是位置上的正定矩阵，以[空间能量](space.md#恒等式)给出 $c^\top L_f c=\mathcal E(c)$。其边导纳 $K_{ij}Q_{ij}$，接地导纳 $f_i r_i$。给出 $a_i=|Y_i|$ 后，$L_f,r$ 都确定，$S_{ij}=\mathbb E[Y_iY_j\mid a]$ 是剩下的零场铁磁 Ising 二点，含两枚振幅。对任意确定实权 $w$，
$$
  \boxed{\quad
      \left(\sum_i w_i\,\mathbb E Q_{ii}\right)^2
          \le N^2\delta\
             \mathbb E\sum_{ij}(L_f^{-1})_{ij}w_i w_j r_i r_j S_{ij}.
         \quad}                                                      \tag{6}
$$
事实上将 $H=\tfrac12\sum_i w_i Y_i^2$ 代入[一次旋转 (4)](space.md#两个独立的旋转参数)。左侧平方内的量是 $-N\operatorname{Cov}(H,M^2)$，由[同点旋转](../saturation/newton/window.md#让初始矩阵多一项)。用 $\mathcal E$ 的矩阵 Cauchy 后，第二因子只需按 $a$ 取条件平均即得。若 $f$ 严格正，费用有限，因为 $L_f$ 至少为接地对角阵，故只须积分 $\sum_i w_i^2 r_i Y_i^2/f_i$。

在[可积二荷纪录](../saturation/newton/moment.md#一只盒上的范数)取 $w_i$ 为一只固定宏观盒的指标，各点 $\mathbb EQ_{ii}\gtrsim b_R$。若 W，(6) 右边的期望除以 $(R^3 b_R)^2$ 必须发散。该检验保留实际步的代价，与[只看报告 Hessian](test.md#结论)的分母不同。它们可以在同一份 $c$ 上作任意分摊再用 Cauchy。这里尚未获得所需的一致上界。有限体积在固定 $R$ 取足够大，再令严格正的附加窗足够小，即可保留原图各无条件矩的任意精度。
