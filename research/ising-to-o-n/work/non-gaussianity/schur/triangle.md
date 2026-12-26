# 留一根空轴时标记二点的三阶三角界

**研究推导，待复核。** 对任意实场的[标记路比较](../../continuity/real-wick.md#被标记的一条路)在一个取等方向附近作二次展开。只需**起始**作用留一根空轴，扰动后允许张满全部轴。得到空轴二点对其余场的梯度估计。在[高斯报告](../overlap/shield.md#有限图的上界)中，这给出了所有报告都垂直于同一轴时的三角形二次变差。

## 有限图

任意有限图，整数 $N\ge2$，单位球面先验，铁磁点积耦合 $J_{ij}\ge0$，置 $\mathbf X_i=\sqrt2 s_i$。作用除 $\sum_{i<j}J_{ij}s_i\cdot s_j$ 外还有
$$
     \sum_i h_i\cdot\mathbf X_i-\tfrac12\sum_i\mathbf X_i^\top L_i\mathbf X_i ,
     \qquad L_i=L_i^\top\succeq0,\qquad L_i e=0,\qquad h_i\perp e ,
$$
$e$ 为同一单位向量。令 $Z_i=e\cdot\mathbf X_i$，$C(i,j)=\operatorname{Cov}(\mathbf X_i,\mathbf X_j)$，
$$
                    K(i,j)=\mathbb E Z_i Z_j .
$$
空轴反号给 $\mathbb E Z_i=0$，$C(i,j)$ 的 $e$ 行列只有 $ee$ 元。$K$ 等于实向量比较中按 $\mathbf X$ 单位的标记核，非负。各点下标允许换成任意非负窗。对实向量 $v$，约定
$$
        v\cdot\nabla_f K(g,l)
           = \left.\frac{d}{d\epsilon}
           K_{h+\epsilon f v}(g,l)\right|_{\epsilon=0}
                      \quad(v\perp e).
$$
它是 $\mathbf X(f)$、$Z_g$、$Z_l$ 的三阶累积量在 $v$ 上的分量。

用[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)读两条指定普通桥，分别从 $f,g$ 到 $l$，置其总质量为 $B_l(f,g)$。用同一份平方半径总扣量，余图配分中实场与二次项的自旋也都乘剩余半径。具体地，密度的方向配分 $Z_N(q)$ 改成当前含场配分，场腿和二次项不得接入桥。这个约定正由实向量比较的标记路展开得到，余图是正积分，故 $B_l(f,g)\ge0$。当 $l$ 为单点时，在一条 $f\to g$ 桥上插一次时间标记即有
$$
              B_l(f,g)=\int T_l^\gamma\,d\mu_{fg}^{h,L}(\gamma).
$$
即使 $l$ 是任意窗，第二条读完再逆走至 $g$ 的标号也固定，不另计一份交换。

## 梯度与缺额

记
$$
   D_l(f,g)=K(f,l)K(g,l)-B_l(f,g),\qquad
   A=\nabla_f K(g,l),\qquad B=\nabla_g K(f,l).
$$
则
$$
 \boxed{\quad
 \begin{aligned}
       D_l(f,g)&\ge0,\\
       |A|^2,\ |B|^2
          &\le2K(f,g)D_l(f,g)
          \le2K(f,g)K(g,l)K(l,f).
 \end{aligned}\quad}                                                \tag{1}
$$
此外任意 $v,w\in e^\perp$ 有
$$
   \boxed{\quad
    |v\cdot A+w\cdot B|^2
        \le 4D_l(f,g)
            \left[\tfrac12K(f,g)(|v|^2+|w|^2)
                            -v^\top C(f,g) w\right].
          \quad}                                                   \tag{2}
$$
这里允许 $f,g,l$ 支撑重叠。没有假设 $D_l$ 在有号窗上半正定。

**证明。** 现在微扰方向取 $e$ 自身，即在原图上加 $\epsilon Z_l$。以 $C_\epsilon$ 表实际协方差，以 $K_\epsilon^\circ$ 表不接场和二次腿的标记核。即使不再有空轴，仍由[实向量比较 (1)](../../continuity/real-wick.md#被标记的一条路)得
$$
                \|C_\epsilon(f,g)\|_{\rm op}
                         \le K_\epsilon^\circ(f,g).
$$
取非负窗时可逐点加总。保留到二阶有
$$
 \begin{aligned}
   e^\top C_\epsilon(f,g)e
       &=K_\epsilon^\circ(f,g)-\epsilon^2D_l(f,g)+O(\epsilon^4),\\
   v^\top C_\epsilon(f,g)e&=\epsilon v\cdot A+O(\epsilon^3),\\
   e^\top C_\epsilon(f,g)w&=\epsilon w\cdot B+O(\epsilon^3).
 \end{aligned}                                                       \tag{3}
$$
首行中两枚外腿相连的全部选项已是 $K_\epsilon^\circ$。否则两枚外腿各自只能接新增的 $e$ 向场。二阶时按两种认法除以 $2!$，给出 $B_l(f,g)$。两个均值之积在二阶给 $K(f,l)K(g,l)$。因扰动前的场和二次项全在 $e^\perp$，此处没有遗漏另外的外腿末端。后两行是累积量微分与反号。有限图有绝对收敛展开，或先在各次停留总时长有界的密度中微分。

首行给 $D_l\ge0$。比较 $|C_\epsilon(f,g)e|^2$ 与 $(K_\epsilon^\circ)^2$，再对转置作同一比较，即得 (1)。更一般地，以 $e+\epsilon v$、$e+\epsilon w$ 为两实方向比较，扣除共同的 $K_\epsilon^\circ$ 并除以 $\epsilon^2$，得
$$
    v\cdot A+w\cdot B
        \le D_l+\tfrac12 K(f,g)(|v|^2+|w|^2)-v^\top C(f,g) w .
$$
对 $(v,w)$ 的共同实倍数优化得 (2)，包括二次项为零的情形。

### 循环三次

固定 $v\perp e$，记 $E_v(f,g)=K(f,g)|v|^2-v^\top C(f,g)v\ge0$。令 $A_f=\nabla_f K(g,l)$，另两项循环定义。由 (2) 取 $w=v$，用 $2A_f=(A_f+A_g)+(A_f+A_l)-(A_g+A_l)$，得到
$$
   \boxed{\quad
    |v\cdot A_f|^2
       \le3\!\!\sum_{(i,j,k)=(f,g,l),(g,l,f),(l,f,g)}
                              D_k(i,j) E_v(i,j).
      \quad}                                                       \tag{4}
$$
所以若一根实际方向的协方差也接近空轴的比较上界，可在该方向多取一份小量。在零场且没有二次项时，这份上界为零。

## 只报告空轴以外的分量

从零场、无二次项出发，$P_\perp$ 是到 $e^\perp$ 的投影，在各点独立读
$$
    dY_k(s)=\sqrt{\lambda_k(s)}P_\perp\mathbf X_k\,ds+dW_k(s),
$$
噪声为 $e^\perp$ 上的标准布朗运动，速率为有界非负可预测量。后验有上述形式，$h_k=\int_0^s\sqrt{\lambda_k}\,dY_k$，
$L_k=P_\perp\int_0^s\lambda_k\,du$。此时 $K_s(f,g)=\mathbb E_s Z_f Z_g$ 为非负鞅。按[报告创新的协方差公式](../positive/regression.md#回归的漂移与噪声)，扩散系数正是 $\sqrt{\lambda_k}\nabla_k K_s(f,g)$，因为后验中两根空轴端和一根已报告端的混合二点为零。因此
$$
 \boxed{\quad
    \frac{d[K(f,g)]_s}{ds}
      \le 2\sum_k \lambda_k(s)
          \min\{K_s(k,f)D_{s,g}(k,f),\
                   K_s(k,g)D_{s,f}(k,g)\}
      \le 2K_s(f,g)\sum_k\lambda_k(s)K_s(k,f)K_s(k,g).
          \quad}                                                   \tag{5}
$$
还可按正交基求和使用 (4)。单位 $v\in e^\perp$ 的 $E_v$ 在真实报告下有
$$
       \mathbb E E_{s,v}(f,g)=
              \mathbb E[\mathbb E_s(v\cdot\mathbf X(f))\,
                          \mathbb E_s(v\cdot\mathbf X(g))],
$$
由全协方差公式即得。此式没有拆开 (4) 中的乘积。

以上方法要求二次展开的基点有一个取等方向。对[薄带复原](../onset/noisy.md)使用的全分量同时报告，基点通常不再满足这个条件。此时 (3) 中用于抵消的常数项可能已经有严格缺额。
