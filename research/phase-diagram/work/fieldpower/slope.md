# 两次角矩之比给出更强的边内比较

研究推导，待复核。用[热核边内的两个比较](arm.md)的 $g,q,d,l,r$，即 $l=d-1$，$r=2d/l$，$d\ge4$。令
$$
    k=\frac p r\ge1,\qquad F_p=\log q-p\log g,
           \qquad p_* = \frac{2d(d-2)}{(d-1)(d-3)} .
$$
在每条开边内有
$$
   \boxed{\qquad
              p\ge p_*\quad\Longrightarrow\quad
                           (g^r F_p')'\le0 .
            \qquad}                                                  \tag{1}
$$
故[边内最小值 (2)](arm.md#比较与分支)中可以把 $p_d$ 换成更小的 $p_*$。在 $d\ge9$ 时 $p_*<8/3$。这仍只把最小值推到分支顶点。

## 两组角的相邻比

采用[两组角表示](phase.md#一次谐波)的 $G_j(\alpha,\beta)$。每一个比 $G_j/G_{j-1}$ 也有 (3) 的表示，$G_0=1$。确实，在该处的多项式证明中把 $P$ 先对同号变元 $u$ 求 $j-1$ 次偏导，然后取 $u=0$ 处的对数导数。所得关于 $w=e^{\mathrm i(\alpha-\beta)}$ 的实有理函数在上半平面有非正虚部，在正半轴上正。只对 $\alpha=0$ 核对，任意共同转动后比值乘回 $e^{\mathrm i\alpha}$。实有理函数只能有非正的实单极点，留数非负，除去这些极点后只剩非负常数。按在 $w=1$ 的值归一即得所述表示。比值在零角附近的极限及其一、二阶导数由谐波收敛给出，因 $G_{j-1}(0,0)>0$，这里仅需 $j=1,2$。也可直接对[任意分场的插入比](../anisotropy/split-field.md#齐次的正实部函数)作相同的单参数限制。

令 $U,V$ 分别是 $G_1$ 与 $G_2/G_1$ 对应的角参数，按质量归一后独立取样。置
$$
       z=\mathbb E U,\qquad w=\mathbb E V,\qquad
       \delta=w-z,\qquad Z(t)=t(1-t),\qquad
               v_1=\operatorname{Var}U,\quad v_2=\operatorname{Var}V .
$$
此处 $w$ 重新表示实数。按 (5) 中的对称表示，可直接使用 $(U,V)$ 的对称化。这两次的份额 $M_B/(l g),Q_B/(l q)$ 依次为 $z$ 和 $z+\delta/2$。其中第二次的边缘方差、两坐标协方差可分别取
$$
          (v_1+v_2)/2+\delta^2/4,\qquad -\delta^2/4.
$$
这是乘开两份单积分再作对称平均，不要求由同一个行列式抽出的两标签独立。

## 带余项的微分式

令 $u=2z-1$，$R_0=\langle L_A\cdot L_B\rangle\ge0$。用[跨臂的出线](cable.md#两枚横荷的矩阵)置
$$
         e=\frac{D_{AB}}{l(l+2)q}-Z(z+\delta/2)\ge0 .
$$
则有
$$
 \boxed{\begin{aligned}
   -\frac{(g^r F_p')'}{4r l g^r}
      ={}& [k(l-2)-(l-1)] Z(z)
             +\frac{l+1}{2}(k-1)u^2+\frac{l+3}{4}\delta^2\\
          &+2[Z(w)-v_2]+2(k-1)v_1
                  +\frac{k-1}{l}R_0+(l-1)e .
 \end{aligned}}                                                     \tag{2}
$$
事实上方向取向 $B$，则 $g'/g=l u$，$F_p'/(r l)=\delta-(k-1)u$。按[两个角混合导数](phase.md#热核边上的混合导数)代入 $g'',q''$，即[边内比较](arm.md#微分式)在使用方差上界前的步骤，分别得
$$
 \begin{aligned}
   \frac{(\log g)''}{4l}
     &=(l-2)Z(z)+2v_1+R_0/l,\\
   \frac{(\log q)''}{4r l}
     &=(l-3)Z(z+\delta/2)+2v_1+2v_2+\delta^2/2
                       +R_0/l-(l-1)e .
 \end{aligned}
$$
相减时把 $2v_2$ 写成 $2Z(w)-2[Z(w)-v_2]$。用
$$
      Z(z+\delta/2)=Z(z)-u\delta/2-\delta^2/4,
          \qquad Z(w)=Z(z)-u\delta-\delta^2
$$
展开，交叉项为 $-(l+1)u\delta/2$。移入 $(g^r F_p')'$ 后得到 (2)。对 $k\ge(l-1)/(l-2)$ 右侧非负，即 (1)。

若取精确球面热核指数 $p=r$，则不同分支顶点的一阶导数和消失，但 (2) 第一项为 $-Z(z)$。要在此指数下得到同样的二阶符号，尚可尝试证明
$$
         2\mathbb E[V(1-V)]+(l-1)e
                          +\tfrac14(l+3)\delta^2\ge z(1-z).
$$
这一步仍未证得。
