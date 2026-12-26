# 任意位置的普通桥一访与实际热响应

研究推导，待复核。三维最近邻零场 XY，取全格自由态。写 $c(P)=\langle z^P\rangle$，$C_P=\cos(P\cdot\theta)$，$G(a-b)=c(a-b)$。令
$$
 \begin{aligned}
     H_{xy}(v)&=c(x+y-2v),\\
     A_{xy}(v)&=H_{xy}(v)/G(x-y),\\
     B_{xy}(v)&=\frac{1}{G(x-y)}
            \sum_{e\ni v}\operatorname{Cov}(C_{x-y},C_e),\\
     \Gamma_{xy}(v)&=\frac{G(x-y)H_{xy}(v)}
                              {G(x-v)^2 G(y-v)^2}.
 \end{aligned}
$$
第一行位置表示单位荷，求和中的 $e$ 为一条真键的端点荷差。第二行是从 $x$ 到 $y$ 的[单份普通桥一访概率](../../../ising-to-o-n/work/xy-threshold/fusion.md#两次极限)。第四行是[两份独立物理流共同汇于一点时的比较因子](junction.md#交换一列的散度)。以下均取欧氏距离，$x\ne y$，写
$$
      r=\min(|x-v|,|y-v|),\qquad s=\max(|x-v|,|y-v|),\quad R=|x-y|.
$$

## 同一位置上的乘积下界

取 $\beta_\chi\le\beta\le\beta_c$，充分大的 $r$ 上一致有
$$
          \boxed{\qquad
         B_{xy}(v)\Gamma_{xy}(v)\ \ge\
                     c_\beta\,\frac{R^2}{r^2s^2}.
          \qquad}                                                   \tag{1}
$$
无须假设 $x,y,v$ 构成的角有固定正下界。甚至可以让 $R=1$ 且 $r\to\infty$。

对三条键 $e_i'=v-(v-e_i)$ 应用[四腿行列式 (1)](../../../ising-to-o-n/work/infrared/sharpness/charge.md#有限图的行列式界)和[一条真键上的有限移荷](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)。得
$$
  [G(x-v+e_i)G(y-v)-G(y-v+e_i)G(x-v)]^2
          \le C_\beta \operatorname{Cov}(C_{x-y},C_{e_i'})H_{xy}(v).
$$
除以 $G(x-v)^2 G(y-v)^2$，对 $i$ 相加，使用[格差比的分离 (3)](plane.md#任意两点的真格差比)。此处 XY 的全格自由态可用反射正性和齐次上下界，参见[严格幂与端点](../xy/endpoint.md#结论)，即得 (1)。

由 $H_{xy}(v)\le G(x-v)G(y-v)$ 还有
$$
        B_{xy}(v)\ge c_\beta\,
               \frac{G(x-v)G(y-v)}{G(x-y)}\frac{R^2}{r^2s^2}.
                                                                    \tag{2}
$$
上式所用的三点比较见[单臂融合的背景矩阵](../../../ising-to-o-n/work/xy-threshold/fusion.md#从弱极限读同一臂)。由[零融合](../../../ising-to-o-n/work/xy-threshold/zero.md#定理)，(2) 右边的常数还可换成随 $r$ 一致趋于无穷的量。

## 假设开温带内

若 $\beta_\chi<\beta_c$，在开温带内几乎每个 $\beta$，同时对任意 $\epsilon>0$ 及上述点位，
$$
 \boxed{\qquad
      A_{xy}(v)\ge c_{\beta,\epsilon}\, r^{1-\epsilon}
          \left(\frac R s\right)^2
          \left(\frac{G(x-v)G(y-v)}{G(x-y)}\right)^2.
       \qquad}                                                      \tag{3}
$$
确实[齐次态全位置热响应](slope.md#齐次态所有位置的界)给 $B_{xy}(v)\le C_{\beta,\epsilon}r^{-3+\epsilon}$，且 $\Gamma_{xy}(v)=A_{xy}(v)G(x-y)^2/(G(x-v)^2G(y-v)^2)$。若 $R\ge r^\delta$，其中 $\delta>0$ 固定，所引证明只用前两段，$r^{-\epsilon}$ 可换成 $\log^{-C_{\beta,\delta}}(2r)$。例如 $R$ 与 $s$ 可比时，$\Gamma_{xy}(v)$ 一致至少为 $c r/\log^C(2r)$。

取 $x=o$，先固定 $v$，再让 $y$ 趋远。此时 $R/s\to1$，$G(y-v)/G(y)\to1$。对[普通单臂](../../../ising-to-o-n/work/xy-threshold/fusion.md#两次极限)的一访概率 $A(v)$ 及实际单臂热预算 $B(v)=\lim_{|y|\to\infty}B_{oy}(v)$ 得到
$$
 \boxed{\qquad
        A(v)B(v)\ge c_\beta |v|^{-2} G(v)^2,\qquad
        A(v)\ge c_\beta\frac{|v|\,G(v)^2}{\log^C(2+|v|)} .
       \qquad}                                                      \tag{4}
$$
特别这里无需寻找附近另一处一访概率大的点。由[按壳总量 (3)](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)及其几乎处处推论，还有
$$
       \sum_{1\le |v|\le L}\frac{G(v)^2}{|v|^2 A(v)}
                         =o_\beta(\log^{1+\epsilon}L).
$$
以上只给实际一访的下界。已有的 $A(v)=o(G(v))$ 与 (4) 相容，尚不能用 (4) 排除开温带。
