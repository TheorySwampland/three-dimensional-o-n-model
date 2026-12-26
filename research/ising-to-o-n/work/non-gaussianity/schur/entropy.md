# 全分量报告的积分三角界

**研究推导，待复核。** [空轴版 (5)](triangle.md#只报告空轴以外的分量)控制三阶累积量的一个方向。这里在全部轴都报告时控制**实际三阶累积量的全部方向**。代价是先按报告时间积分。证明用标记核与协方差之间的差及交换两个位置后的三阶对称性。

## 结论

任意有限图、固定整数 $N\ge2$，零场、铁磁点积作用、单位球面。令 $\mathbf X_i=\sqrt2 s_i$，在 $S$ 上观测
$$
          dY_i(s)=\sqrt{\lambda_i(s)}\mathbf X_i\,ds+dW_i(s),
                                  \quad 0\le s\le t ,
$$
$W_i$ 为独立标准 $N$ 维布朗运动。可预测速率有界非负，同一点各分量等速。固定非负窗 $f$，不要求支在报告区。下式均在给定报告的后验中计算，省略时间下标。置
$$
 \begin{aligned}
    C_i &=\operatorname{Cov}_s(\mathbf X(f),\mathbf X_i),&
    C_{ki}&=\operatorname{Cov}_s(\mathbf X_k,\mathbf X_i),\\
    T_{ik}&=\operatorname{cum}_s(\mathbf X(f),\mathbf X_i,\mathbf X_k),&
    G_i&=\sum_{k\in S}\lambda_k C_k C_{ki}.
 \end{aligned}
$$
$K_i$ 表该后验在 $f,i$ 之间的[未接场标记核](../overlap/current.md#有限图上的试验)，不限制路径，按 $\mathbf X$ 单位。用 $|\cdot|$ 表矩阵或张量的 Frobenius 范数。取
$$
       L=1+2\sqrt N\,\|f\|_1,\qquad 0<\delta\le L .
$$
若 $\lambda_i(s)$ 随时刻不增，例如每点可选一次停读时刻，便有
$$
 \boxed{\quad
    \mathbb E\int_0^t\sum_{i,k\in S}
          \frac{\lambda_i\lambda_k |T_{ik}|^2}{\delta+K_i+K_k}\,ds
     \le c_N\log(2+L/\delta)\,
             \mathbb E\int_0^t\sum_{i\in S}\lambda_i|G_i|\,ds .
       \quad}                                                       \tag{1}
$$
特别可以全程常速。右边保留了中间各位置矩阵积的相加，也可用
$$
                 |G_i|\le\sqrt N
                        \sum_k\lambda_k K_k K^\circ(k,i)
$$
逐项放大，其中 $K^\circ$ 是同一后验的标记核。速率可重新打开时，可把右侧最后一份 $\lambda_i$ 换成任一有界非负不增的适应上界 $w_i\ge\lambda_i$。若每行只读到 $K_i$ 首次升至给定的 $H_i>0$，还可把分母换成 $H_i+H_k$ 并去掉对数，见下文。

## 矩阵透视函数

对 $K>0$、$\|C\|_{\rm op}\le K$ 写
$$
      P=C/K,\qquad r=N-|P|^2,\qquad
      R(K)=\log\left(1+\frac{L}{K+\delta}\right),\qquad
      A=32N(1+R(0)).
$$
置
$$
                 \Phi(K,C)=K\big[A r+R(K)r^2\big] .
$$
$\Phi$ 非负，$\partial_K\Phi\ge0$，$|\partial_C\Phi|\le c_N A$。第二项用 $(KR)'=R+KR'\ge0$ 及固定 $C$ 时 $r$ 不减。对增量 $(a,B)$ 置 $D=B-aP$，则
$$
 \boxed{\quad
     -D^2\Phi[(a,B),(a,B)]
       \ge \frac{|D|^2}{K}
         +\frac12\frac{r^2 a^2}{K+\delta}
                           \frac{L^2}{(K+\delta+L)^2}.
       \quad}                                                       \tag{2}
$$
这里左侧的 $D^2$ 指 Hessian。实际上置 $b=-KR'$、$c=-K(2R'+KR'')$，有
$$
  c=\frac{K L[(2\delta+L)(K+\delta)+\delta L]}
                {(K+\delta)^2(K+\delta+L)^2}
      \ge \frac{K L^2}{(K+\delta)(K+\delta+L)^2}\ge b^2.
$$
沿上面的增量求两次导数，$K A r$ 的二阶导乘 $K$ 给 $-2A|D|^2$。$K Rr^2$ 的同一量为
$$
       -c r^2 a^2+2K R'a\,d(r^2)[D]+R\,d^2(r^2)[D,D],
$$
其中 $d$ 只对变量 $P$ 求导。$|d(r^2)[D]|\le4r\sqrt N|D|$，
$d^2(r^2)[D,D]\le8N|D|^2$。交叉项至多 $c r^2a^2/2+32N|D|^2$，得到 (2)。

## 在真实报告上积分

按[真实报告中的标记桥](../overlap/current.md#有限图上的试验)，$K_i$ 的漂移非正。记其创新系数在位置 $k$ 为 $\sqrt{\lambda_k}a_{ik}$，$a_{ik}$ 是 $N$ 维向量。具体可取 $a_{ik}=\nabla_{h_k}K_i$，其中 $h_k=\int_0^s\sqrt{\lambda_k}\,dY_k$。单位球上报告的二次作用是常数。由[实场比较](../../continuity/real-wick.md#被标记的一条路)及后验协方差微分，
$$
       \|C_i\|_{\rm op}\le K_i,\quad |C_i|\le L,\qquad
       dC_i=-G_i\,ds+
                    \sum_k \sqrt{\lambda_k}\, T_{ik}\,d\widetilde W_k .
$$
这里 $\widetilde W$ 为报告创新。最后一式由两个一阶后验均值的乘积公式直接得到。没有连接 $f$ 支撑的分量时 $K_i=0$，其相应张量也为零，可删去。否则 $K_i>0$ 由实场配分的正性及固定一条连路可见。

对每个 $i$ 取 $P_i=C_i/K_i,\ r_i=N-|P_i|^2$，置
$$
      E_{ik}=\frac{|T_{ik}-P_i\otimes a_{ik}|^2}{K_i}
             +\frac{r_i^2 |a_{ik}|^2}{K_i+\delta}
                        \frac{L^2}{(K_i+\delta+L)^2} .
$$
$P_i\otimes a_{ik}$ 按三个张量指标的原顺序。零场初值有 $C_i=K_i I_N$，所以 $\Phi(K_i,C_i)$ 从零起。对每个 $i$ 在 $w_i\Phi$ 上用 Itô 公式及 (2)，$dw_i$ 与 $K_i$ 的漂移均给非正贡献，得到
$$
        \mathbb E\int_0^t\sum_k w_i\lambda_k E_{ik}\,ds
            \le c_N A\,\mathbb E\int_0^t w_i |G_i|\,ds .
                                                                    \tag{3}
$$
可先在场、$K_i$ 和逆数有界时停止。积分上界中 $G_i$ 在固定有限图上一致有界，非负末项可略去，移去停止用 Fatou。对不增权取右连续版或左极限版在时间积分中等价，乘积中 $\Phi$ 的过程连续。

## 交换两处读数

仅须对每一对 $i,k$ 说明
$$
            |T_{ik}|^2\le c_N(K_i+K_k+\delta)(E_{ik}+E_{ki}).
                                                                    \tag{4}
$$
若 $r_i\ge1/2$，用
$$
        |P_i|\le\min(\sqrt N,L/K_i)
                    \le c_N\,L/(K_i+\delta+L).
$$
于是 $|P_i\otimes a_{ik}|^2\le c_N(K_i+\delta)E_{ik}$，加上第一项差的平方即得。

若 $r_i<1/2$，$P_i$ 的每个奇异值至少 $1/\sqrt2$，因为每个至多一。把 $T_{ki}$ 的后两个指标换序，它恰为 $T_{ik}$。交换后的 $P_k\otimes a_{ki}$ 在 $i$ 指标上只用方向 $a_{ki}$。将该指标投影到 $a_{ki}^\perp$，向量为零就用恒等。投影后 $P_i\otimes a_{ik}$ 的平方范数仍至少为 $(N-1)|a_{ik}|^2/2$。由两次相减，
$$
              \tfrac{N-1}{2}|a_{ik}|^2
                      \le 2K_i E_{ik}+2K_k E_{ki}.
$$
再次用 $|P_i|\le\sqrt N$ 即得 (4)。即使 $i=k$，两个分量指标仍可交换。乘 $\lambda_i\lambda_k$，求和后由 $\lambda_i\le w_i$ 及 (3) 得 (1)。

## 任意各行门槛

给出各行确定的 $H_i>0$。即使实际速率全程不变，也有
$$
 \boxed{\quad
 \mathbb E\int_0^t
   \sum_{\substack{i,k\in S\\ K_i\le H_i,\ K_k\le H_k}}
         \frac{\lambda_i\lambda_k |T_{ik}|^2}{H_i+H_k}\,ds
    \le c_N\mathbb E\int_0^t\sum_i w_i|G_i|\,ds .
       \quad}                                                       \tag{5}
$$
确实 (2)–(3) 对每个 $i$ 单独取 $L=\delta=H_i$，此时 $A$ 是绝对的维数常数。前面用 $|C_i|\le L$ 只在 (4) 的首种情形，且 (5) 左侧只在 $K_i\le H_i$ 时需要该处估计，直接用 $|P_i|\le\sqrt N$ 和 $L/(K_i+\delta+L)\ge1/3$ 即得。若各点从一开始观测，至首次 $K_i\ge H_i$ 时停止该点，就可舍去和式中的限制并取 $w_i=\lambda_i$。

在[带外三阶检验](../overlap/outside.md#结论)中，可把一份有号窗预先拆成正负两窗后使用以上各式。仍需控制随机分母，或控制高响应位置的停读影响。这里没有证明单个固定实场下的三角界。
