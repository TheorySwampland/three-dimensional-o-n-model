# 真实小场的严格幂和逐表的三次逆矩积分

研究推导，待复核。三、四分量分别采用[减轴带](triple.md#真实减轴带)、[减平面带](../enhancement/interior.md#结论)的假设 (A)，包含原点 $\beta\in\mathcal D_N$。写
$$
           M_q(h)=M(\beta,\beta-q,h),\qquad
           m_x(a,h)=r_x\langle\cos\theta_x\rangle_{a,\beta,h}.
$$
后式为在零场表上读取的自由角极限，普通边 $\beta r_i r_j$，场 $h r_i$，不加易轴。$\lambda_q$ 取任一零场周期聚点的表律。

## 结论

对**每个** $0\le q<q_*$ 有 $\delta=\delta(q)>0$，固定任意 $1<p_0<3/2$，有 $c>0$，使充分小的 $h>0$ 满足
$$
 \boxed{\quad
       \lambda_q m_0(a,h)\le M_q(h)
      \le M\left(\beta+c[\log(1/h)]^{-1/p_0},\beta-q,h\right)
      \le C h^{1/5+\delta} .
       \quad}                                                        \tag{1}
$$
对**每个** $0<q<q_*$，还成立
$$
 \boxed{\qquad
     \int_0^1\frac{dh}{m_0(a,h)^3}<\infty\quad
                        \lambda_q\text{ 几乎必然},\qquad
     \int_0^1\frac{dh}{M_q(h)^3}<\infty .
       \qquad}                                                       \tag{2}
$$
若以固定充分大的邻域平均代替单点 $m_0$，则 (2) 第一项在 $\lambda_q$ 下也可积。特别对几乎每张表 $m_0(a,h)/h^{1/3}\to\infty$，真实量也如此。这里 $q=0$ 只给 (1)。

## 真实量上界

固定 $q<q_1<q_2<q_*$。在 $q_2$ 用[三分量严格幂](window.md#结论)或[四分量严格幂](../enhancement/seal.md)，选 $1<p<2$ 使 $G_{q_2}(x)\le C(1+|x|)^{-p}$。在有限周期上固定 $h>0$，先取边长充分大。按[五次方场界](../enhancement/flow.md#在角图的两个场之间移动)，$0\le s\le q_2$ 可在所需的有限组距离上一致用同一幂上界。该证明的分散路径到 $R=\lceil C M^{-2/p}\rceil$，$M$ 为该周期 $s$ 处的高场磁化，$M\ge c h$。球内所需上界的半径至多 $C'h^{-2/p}$。

记 $D=E_h a_0-E_0 a_0$。在三分量用[较小余量](minimum.md#结论)的 (1) 取 $k=\lceil C_0\log(2/h)\rceil$。沿[分散路径](../enhancement/flow.md#一束分散的路径)的 (2) 右端，$D$ 改为 $D+e^{-c k}$，$\|V_i\|^2$ 上界多乘 $\log(2k)$，混合积及首尾差不改。于是
$$
    D+e^{-c k}\ \gtrsim_p\ \frac{M^{2+4/p}}{\log(2k)} .
$$
因 $M\ge c h$，可取 $C_0$ 足够大以吸收指数项。四分量直接有不带对数的同式。令 $\Pi(s)$ 为有限周期高场与零场每点压强之差，则由[单符号比较](sign.md#一个符号怎样入球)或[被动平面比较](../enhancement/passive.md#不动活动平面的上尾比较)，有
$$
      \partial_s\Pi\ge c D\ge\frac{c_p}{\log(2k)}
                              (\Pi/h)^{2+4/p} .
$$
先从 $q_1$ 积到 $q_2$ 再取体积极限，最后用右割线得
$$
           M_{q_1}(h)\le C
              [h\log(2+\log(2/h))]^{p/(p+4)}.
$$
因 $p>1$，可固定 $\delta>0$ 将此式上估为 $C h^{1/5+\delta}$。

要移动活动强度，用[真实升温的有限周期比较](slope.md#真实升温的区间)及[三分量替换](sign.md#结论)，在边长最接近 $h^{-4}$ 的偶周期取 $b=c[\log(1/h)]^{-1/p_0}$。以 $\gamma$ 的单调性，在右侧把 $\beta-b$ 增至 $\beta$，有
$$
 M_\Lambda(\beta+b,\beta-q,2h)
            \le M_\Lambda(\beta,\beta-q_1,2h)+h^{10}.
$$
体压强和周期每点压强差为 $O(h^4)$，由 $[h,2h]$、$[2h,3h]$ 依次取割线，两者磁化至多各付 $O(h^3)$。故所求体量至多为 $M_{q_1}(3h)+O(h^3)$。固定零场表读正场的上界由[半径单调与冻结](plane.md#真实上盖及冻结)，证明 (1)。

## 单张表上的下界

先在几乎处处的 $q>0$ 使用[三分量的矩](moment.md#结论)或[四分量的矩](../enhancement/unit.md#结论)。令 $B=Q_l$ 足够大，取 $R=2^j$，
$$
   u_R=R^{-3}\sum_{Q_R}G_q,\qquad h_R=(R^3\sqrt{u_R})^{-1},
   \qquad m_B=|B|^{-1}\sum_{i\in B}m_i .
$$
则
$$
     \lambda_q\!\left[\left(\frac{\sqrt{u_R}}{m_B(a,h_R)}\right)^3\right]
                        \le C_q                                      \tag{3}
$$
对 $R>2l$ 一致。这里没有先交换表与场单调极限。取 $D=Q_{2R}$，把全格场缩到 $D$。置
$$
 W=\sum_{x,y\in D} A^a(x,y),\qquad
 H=\frac1{|B|}\sum_{i\in B,\ y\in D}A^a(i,y),\qquad
             t=\min(h_R,W^{-1/2}).
$$
固定表上的角 Ginibre 给 $m_B(a,h_R)$ 不小于只加此局部场的值。用自由角图的磁腿配对，$E_a e^{t\sum_{D} X_y}\le\exp(Ct^2 W)$，分子只留一次项得到 $m_B(a,h_R)\ge c tH$。

$W/(R^6u_R)$ 有全部固定阶正矩，因每一对有相应上界且固定倍盒和可比。对 $H$，以 $T_B(0,y)$ 记平均两只端盒的读数，因 $y+B\subset D$ 当 $y\in Q_R$，有
$$
      H\ge\sum_{y\in Q_R}T_B(0,y).
$$
以 $G_q(y)/\sum_{Q_R}G_q$ 作概率权，Jensen 和固定盒的六次逆矩给 $\lambda_q[(R^3u_R/H)^6]\le C$。中心重合时，可在 $T_B(0,0)$ 中只取对角和，由局部密度及 $B$ 充分大也有该逆矩。由 Cauchy，(3) 成立。

$h_R/h_{2R}$ 在两个严格大于一的常数之间，用盒和单调及固定倍放大。逐段 $[h_{2R},h_R]$ 以较小场的磁化估计分母，故
$$
     \lambda_q\int_0^1\frac{dh}{m_B(a,h)^3}
          \le C_q+C_q\sum_R\frac1{R^3u_R^2}<\infty .
$$
大场段可用任一已估的更小 $h_R$。最后用 $u_R\gtrsim g_q(R)$ 和[三分量外割](range.md#减轴导数和外割)或[四分量外割](../enhancement/cut.md#结论)。在每一张半径处处正的表上，接场至公共角点，用零场角二点三角式得
$$
       m_0(a,h)\ge
          \min_{x\in B}\{r_0 C^a(0,x)\}\, m_B(a,h).
$$
右侧系数几乎必然严格正，毋须它有三次逆矩。于是有单点的几乎必然结论。对任意 $q>0$ 的例外聚点，可从左侧一个好点用有序耦合传递这些结论，因为各个有场冻结值对每个半径递增。真实量的积分由 (1)、平移不变性及 Jensen 传递。最后在 $[h/2,h]$ 上用单调性，得到所述严格的小场下界。
