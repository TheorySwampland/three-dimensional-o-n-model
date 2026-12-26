# 真二荷向外的完整物理电流记录

**条件定理，研究推导待复核。** 取[任意两枚负端](distant.md)的三维零场最近邻自由 XY 与非零磁场全格距极限。在物理源
$$
                      P-Q=2x-y-y'
$$
下，按实际磁矩 $C(P-Q)$ 归一，记单份物理定向电流的律为 $\mathbb P_Q$。重数取非负整数，每条边的两个方向分别记录，散度取所给的整数荷表。设 $R=\min(|y-x|,|y'-x|)$，$1\le h<R$，$\mathcal F_h$ 为两个端点都在 $x+Q_h$ 内的全部边的有向重数。则存在概率律 $\mathbb P_\infty$，使
$$
   \boxed{\quad
     \|\mathbb P_Q-\mathbb P_\infty\|_{\mathrm{TV},\mathcal F_h}
                        \lesssim (1+\log(R/h))^{-1/2} .
        \quad}                                                       \tag{1}
$$
不要求两端的距离可比，不要求不同的负端，允许任意正混合。几何记录无须各自固定。特别所有边的重数读取后再用共同概率核增加局部配对、编号或删选，仍有同一上界。极限电流在每个有限位置的散度为 $2x$。

## 先固定全部有向重数

取任一有限的所读边集，记一张有向计数表为 $X$，其散度为 $\partial X$。按[局部展开 (2)](../../large-charge/jointbox.md#局部权和中性团)，删去所读的无向边，所得图用星号表示。记

$$
       P_X=P-\partial X,\qquad
       w_X=(Z_*/Z)\prod_e\frac{(\beta_\chi/2)^{X_e}}{X_e!} .
$$
乘积按有向边取。对任意外部整数表 $B$ 有
$$
        \sum_X w_X C_*(P_X-B)=C(P-B).
$$
等式在大自由盒中逐项成立，固定内盒先取热力学极限，所读边的绝对级数可统一求和。故 $\mathbb P_Q(X)=w_X C_*(P_X-Q)/C(P-Q)$。$P_X$ 可有任意多的正腿和负腿，以下不逐张估计其大小。

在每个 $X$ 上用删边图的[定向数内积](../pole/gram.md#有限图内积)，置
$$
      e_X=N_{P_X-Q},\qquad V_{X,s}=L_s^{-1}
                     \operatorname{av}_{z\sim\pi_s} N_{P_X+Q-4z}.
$$
这里 $h\ll s\ll R$，$L_s,\pi_s$ 见[真二荷终点的混合](barycenter.md)。按 $w_X$ 作直和。对任意事件 $E\in\mathcal F_h$，双定向恒等式给
$$
 \begin{aligned}
   (\mathbf1_E e,e)&=C(P-Q)\mathbb P_Q(E),\\
   (\mathbf1_E e,V_s)
       &= L_s^{-1}\operatorname{av}_z C_*(2z-Q)
                   \sum_{X\in E} w_X C_*(P_X-2z),\\

    (V_s,V_t)&=(L_s L_t)^{-1}\operatorname{av}_{z,w}
                      C_*(2z-2w)\, C(P+Q-2z-2w).
 \end{aligned}
$$
末行已恢复全部 $X$。特别第一行的 $X$ 是原来有源图中计数表的全部方向，未把它换成两份流的无向重数。

## 用同一张删边图计算小孔

$C_*(2z-2w)$ 可增边至 $K(z-w)$。$C_*(2z-Q)$ 与完整读数的差由[同阶小孔 (8)](arm.md#小孔及任意宽度的远腿)及[两层小孔 (3)](distant.md#远近两端的普通桥)估计。这里任意所读边都在 $x+Q_h$ 中，保留避开此盒的步列后删边只会增重，正是两处证明所需的单向比较。于是若 $M=C(P-Q)$，某个 $\eta,\epsilon>0$ 有
$$
 \begin{aligned}
   (\mathbf1_E e,V_s)&=M\left(\nu_s(E)+O\big((s/R)^\epsilon
                                    +(R/s)^3(h/R)^\eta\big)\right),\\
   \nu_s(E)&=L_s^{-1}\operatorname{av}_{z\sim\pi_s}
                                   K(x-z)\mathbb P_{2z}(E).
 \end{aligned}
$$
余两项的估计正是[同一批内壳](arm.md#同一批内壳)及[近外腿作辅助](distant.md#保留近外腿作辅助)。对 $s\ll t\ll R$，

$$
       (V_s,V_t)\le M(1+C(s/t+t/R)^\epsilon),\qquad
       \|V_s\|^2\lesssim M .
$$
因此对任意概率权 $\lambda_s$，
$$
   \left\|\mathbb P_Q-\sum_s\lambda_s\nu_s\right\|_{\mathrm{TV},\mathcal F_h}^2
       \lesssim\sum_s\lambda_s^2+
           \sum_s\lambda_s\left[(s/R)^\epsilon+
                                    (R/s)^3(h/R)^\eta\right].        \tag{2}
$$
确实右边控制 $\|e-\sum_s\lambda_s V_s\|^2/M$，再在 $\mathbf1_E e$ 上用 Cauchy。只在右边小于一时需要此步。

给定两个近端半径 $R,R'$，令 $a=\log(R/h)$，$a'=\log(R'/h)$。取 $0<\rho<\min(1,\eta)/20$，当 $a\le a'\le(1+\rho)a$ 且 $a$ 充分大时，用
$$
                (1-2\rho)a\le\log(s/h)\le(1-\rho)a
$$
内全部二幂等权。两次 (2) 可用同一份混合，右边均为 $O(1/a)$。沿 $a$ 的几何列求和，对所有 $a'\ge a$ 得 $O(1/\sqrt a)$ 的总变差上界。故每盒上有全变差极限，彼此相容，给出 (1)。通过在每个固定位置读取其全部邻边，即得所述散度。
