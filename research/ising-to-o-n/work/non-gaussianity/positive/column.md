# 读完一条普通桥后的远端响应有二阶强极限

**研究推导，待复核。** 采用[同号远腿](scale.md)的三维最近邻球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W、可积二荷牛顿内尺度 $r$ 和远尺度 $s\gg r$。两端 $c_r,c_s$ 趋于同一正数，不限制 $s g_s/(r g_r)$。$W$ 是该页的非负光滑外窗，规范为 $V(0,W)=\sqrt{g_r}$。先取偶周期热力学极限。

对普通磁窗 $F$，$X_F,Y_F$ 是相互正交的实色，含 $\sqrt2$。读完一条普通桥后，令 $q$ 为余量，余图实色含实际半径。用
$$
 P_q(tF)=\langle e^{tX_F}\rangle_q,\qquad
 K_q(F,W;t)=\langle Y_F Y_W\rangle_{q,tF},
 \qquad V_q(F,W)=K_q(F,W;0).
$$
无下标用原图。连续极限写 $h(F)=\int F$，$G(F,F)=\int F(G*F)$，$G(x)=1/|x|$。

## 结论

取固定非负光滑紧支内窗 $p,u,F$，实际权按 $[p]_r,[u]_r,[F]_r$。在完整的 $p\to u$ 普通桥测度 $\mu_{pu}$ 下，对每个固定 $t\in\mathbb R$，
$$
 \boxed{\qquad
  \int\left|
         P_q(tF)\,K_q(F,W;t)-
                h(F)\exp\big(t^2G(F,F)/2\big)
            \right|^2\,d\mu_{pu} \longrightarrow 0 .
 \qquad}                                                        \tag{1}
$$
特别在 $t=0$ 得 $V_q(F,W)$ 的二阶强集中。还可逐项读取任意固定 Taylor 系数。$p,u$ 可换成逐点受同一个固定内窗支配的非负格点权。不要求三枚内窗彼此分离。

## 与外场相关的二阶范数

先取一枚非零的普通窗 $f\ge0$ 和同窗桥 $\mu_{ff}$。对每个固定 $t>0$ 有
$$
  \int P_q(tf)\left|K_q(f,W;t)-K(f,W;t)\right|^2\,d\mu_{ff}
       \le \frac{2P(tf)}{t^4}
               \left(\langle Y_W^2\rangle_{tf}
                          -\operatorname{Var}_{tf} X_W\right)
        \longrightarrow0 .                                       \tag{2}
$$
不等式是[反向实场 (1)](../plateau/current.md#带场的二次型界)。为见极限，将右边括号写成
$$
              \langle X_W\rangle_{tf}^2
                      -\langle X_W^2-Y_W^2\rangle_{tf}.
$$
两项的极限都是 $t^2 h(f)^2$。第一项用[单弱端的交错](../traceaxis/tilt.md#与普通源相同的交错)或[同号远腿](scale.md#结论)，第二项是同号远腿的实部。实指数可逐系数求和，因[同窗的计数 (2)](../arrival/join.md#同窗及协方差差额)给出带两枚外腿的高斯级数上界，单腿亦然。这里始终在格图上先相减两份平方。

另一方面，在 $\mu_{ff}$ 下，$P_q(tf)$ 对每个固定 $t$ 在一次范数中趋于 $\exp(t^2G(f,f)/2)$。可用[实场亲和度 (2)](../plateau/affinity.md#两个实场)及 Cauchy，也可由[末图的固定阶矩](../arrival/linear.md#结论)及高斯级数支配。故
$$
                   P_q(tf)\,K_q(f,W;t)^2
$$
一致可积并在一次范数中趋于 $h(f)^2\exp(t^2G(f,f)/2)$。这是先由 (2) 对平方根取二阶范数，再用 Cauchy。

## 将场强移回零并换窗

在每份固定余图上，以 $D_q=V_q(f,f)$ 记同窗方差。对 $a>0$ 有
$$
   V_q(f,W)\le (1+a^2 D_q/2)\,K_q(f,W;a),
   \qquad
   P_q(af)\ge1+a^2D_q/2+a^4 D_q^2/24 .
$$
前式由[单腿谱表示](../arrival/linear.md#一根弱腿的两场亲和度)得到，未将方差归一时谱支在 $[0,D_q]$。后式只用四次项和 Jensen。因此 $V_q(f,W)^2\le C P_q(af)K_q(f,W;a)^2$，它在同窗桥下也一致可积。对任意 $t>0$，又有
$$
   P_q(tf)^2\le P_q(2tf),\qquad
   K_q(f,W;t)\le4K_q(f,W;2t).
$$
仍只用 Cauchy 和同一谱表示。故 $\big(P_q(tf)K_q(f,W;t)\big)^2$ 一致可积。对 $t=0$ 的依概率收敛，可用[整行的一次范数式 (2)](../plateau/current.md#无场时的任意弱探针)，或用余图同窗四阶亏损趋零及单腿交错。

换回 $p,u,F$。当 $F$ 逐点支配 $p,u$ 时，直接用 $f=F$ 并逐路径支配即得 (1)。对一般 $F$，取大窗 $H\ge p+u+F$。每一固定阶的
$$
         [t^{2j}]\big(P_q(tF)K_q(F,W;t)\big)
              =\frac1{(2j)!}\langle Y_F Y_W X_F^{2j}\rangle_q
$$
在非负 $F$ 上有非负系数，并且是 $F$ 的 $2j+1$ 次齐次式。同窗结果可逐阶取系数。具体地，先在非负实轴用 (1)，再用固定大于所需区间的场强控制系数尾。也可用前向差商，误差在二阶范数中为 $O_j(\delta)$，所需导数由固定更大场强的非负级数控制。于是对 $H+\ell F$ 取 $2j+2$ 个不同非负 $\ell$，逐阶插值得 $F$ 的结论。最后以 $H$ 的更大场强控制 $F$ 的所有级数尾，给出 (1)。负 $t$ 由偶性处理。

这条二阶估计只在给定**普通桥**后使用。若旧桥本身是 $p\to W$，原来的 (2) 不能直接给出相对于 $V(p,W)$ 的相同结论。
