# 两轴源的行列式中，单个跨块元已经给出所需的双端增益

研究推导，待复核。沿用[两根强空轴](pair.md)的有限图。目标是
$$
        B T\le C\left[L R+D K(f,b)K(g,b)\right],                   \tag{1}
$$
窗可为任意非负表。下文把问题化成一个二阶子式平方和的居中估计。该估计尚未解决，但行列式中另一个主项可以全部按 (1) 支付，不出现 $K(b,b)$。

## 只对实际活动场作两阶展开

置 $u_\pm=(X\pm\mathrm iY)/\sqrt2$，在原图上另加 $\sqrt2 t X_b$，$t\ge0$，普通作用不变。写
$$
       F(x,y)=E_t\exp(x u_+(f)+y u_-(g)),\qquad F_{ij}=[x^i y^j]F .
$$
$P_t$ 是此时两条指定 $f,g$ 路的质量，不准把外腿接到真实场上，仍以当前配分归一。记 $P$ 为原图上两条 $f,g$ 和一条 $b,b$ 的三路指定质量。则
$$
 \begin{aligned}
   F_{10}&=t K(f,b)+O(t^3),\qquad F_{01}=t K(g,b)+O(t^3),\\
   F_{11}&=B+O(t^2),\quad F_{21}=t L+O(t^3),\quad F_{12}=t R+O(t^3),\\
   P_t&=D+t^2(P-D K(b,b))+O(t^4),\\
   F_{22}&=P_t/2+t^2 T+O(t^4).
 \end{aligned}                                                     \tag{2}
$$
最后一式在 $f$ 组、$g$ 组各取一枚接场有四种选择，其余一对直接连接。两组都不接场时有两种配对，已计入 $P_t/2$。有限图固定后再令 $t$ 下降，故无需余项一致。

## 行与列边缘

按[同一强平面的二元行列式](../center/product.md#二元行列式)，有非负系数多项式逼近
$$
          F\simeq\det\begin{pmatrix}
                I+xU & xH\\
                -yH^{\mathsf T} & I+yV
                       \end{pmatrix},\qquad U,V\succeq0 .
$$
对每个逼近将两对角块转成对角矩阵，写 $p=\operatorname{tr}U$、$q=\operatorname{tr}V$、$a_i=p-U_{ii}$、$c_j=q-V_{jj}$。于是 $0\le a_i\le p,\ 0\le c_j\le q$。暂用 $F_{ij}$ 表示逼近的系数。按共有跨块元数分类，
$$
 \begin{aligned}
       B'&=\sum_{i,j}|H_{ij}|^2=F_{11}-pq,\\
       L'&=\sum_{i,j}a_i |H_{ij}|^2=F_{21}-q F_{20},\\
       R'&=\sum_{i,j}c_j |H_{ij}|^2=F_{12}-p F_{02},\\
       I&=\sum_{i,j}a_i c_j|H_{ij}|^2,\qquad
            W=\|\wedge^2 H\|_{\rm HS}^2,\qquad
             F_{22}=F_{20}F_{02}+I+W .
 \end{aligned}
$$
有纯矩阵界
$$
           \boxed{\quad B'I\le 2 L'R'+8pq W .\quad}                \tag{3}
$$
确实把左端展开成 $a_i c_j |H_{ij} H_{kl}|^2$ 的和，逐项写成交换过列的乘积与二阶子式之和。前者的平方和正好是 $L'R'$，后者用 $a_i c_j\le pq$，把两个行号和列号分别排序各付二。这个比较允许 $H$ 没有任何逐项符号。

## 只剩纯二阶子式

固定 $t$，对任一逼近及其任一收敛子列，记 $W(t)$ 为子式平方和极限。因 $0\le W\le F_{22}$，这样的极限总存在。由 (2) 与 $F_{20},F_{02}=O(t^2)$，有 $I=O(t^2)$、$W(t)\to D/2$。于是 (3) 给出
$$
  0\le B\liminf_{t\downarrow0} I(t)/t^2
      \le B\limsup_{t\downarrow0} I(t)/t^2
      \le 2LR+4D K(f,b)K(g,b).
$$
若 $B=0$，目标已平凡。$I(t)$ 表与 $W(t)$ 同一子列上的极限。故对 $B>0$，
$$
   B T\le 2 LR+4D K(f,b)K(g,b)
              +B\liminf_{t\downarrow0}
                         \frac{W(t)-P_t/2}{t^2}.                   \tag{4}
$$
特别只需将最后一项控制在 (1) 右端固定倍以内。反过来由 (2) 和 $I\ge0$，若 (1) 成立，那么任一这样的 $W(t)$ 的上极限版本都满足同一个上界。这里没有把 $W(t)$ 直接认成两条场外指定路的质量。$t=0$ 两者一致，仅有此事实无法删除二次项。
