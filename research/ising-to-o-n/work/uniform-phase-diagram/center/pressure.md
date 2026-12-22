# 正场磁化控制多点投影扰动的压强

三维最近邻单位球面铁磁，$3\le N<\infty$，$\beta$ 在正紧区间内，$m_\beta=0$。写 $\alpha=1/567077$，采用[正场磁化幂界](../ordering/power.md)。以 $\pi$ 记零场平移不变态。以下为研究证明，待复核。

## 结论

在边长 $L\ge4$ 的立方环面上取零场概率 $\mu$，体积 $V$。隐去一根轴 $T$ 的符号，在 $T^\perp$ 上记投影 $z_i$。实测试 $F(z)$ 在闭球乘积的邻域光滑，假定
$$
         \sup_{z,i}|\partial_i F|\le1,\qquad
                     \sup_z\|\nabla^2 F\|_{\rm op}\le1 .
$$
允许任意跨点导数。设 $F$ 在某个保持 $T$ 的共同正交变换下反号。对 $|u|\le1$ 有
$$
     \boxed{\qquad
          V^{-1}\log\mu e^{uF}
              \le C\left(|u|^{1+\alpha}+L^{-1}\right).
        \qquad}                                                      \tag{1}
$$
常数只依赖 $N$ 及逆温度范围。若 $F$ 仅受两项导数限制，**不要求反号**，把环面按原立方体切开，将 $F$ 看作盒内投影表的函数，则
$$
     \boxed{\qquad
          V^{-1}\log\mu e^{u(F-\pi F)}
              \le C\left(|u|^{1+\alpha}+L^{-1}\right).
        \qquad}                                                      \tag{2}
$$
证明 (2) 时 $F$ 内部怎样读周期缝都不改变常数。将左侧的 $\mu$ 换成原格任意外自旋下的盒内 Gibbs 律或其混合，两式也成立。与[投影的平方距离 (3)](hamming.md#一沿被略去的轴加场)相比，对这类光滑测试可以用完整的指数 $\theta=\alpha/(1+\alpha)$ 控制每点读数差。

## 一　方差估计中的条件磁化

令 $S=\sum_i T_i$，以每点计压强
$$
           P(h,t)=V^{-1}\log\mu e^{hS+tF}.
$$
由隐藏轴共同反号，$P$ 关于 $h$ 偶且凸。取 $0\le t\le u,\ h\ge4u>0$，负向扰动换 $F$ 的符号即可。按[非局部势 (2)、(3)](transport.md#一非局部势)，权 $d_i=h$，扰动 $tF$ 在加权坐标的 Hessian 范数至多 $1/4$。保留方差式中间的 $m_i$，得到
$$
 \boxed{\qquad
    0\le P_{tt}(h,t)
      \le \frac2h P_h(h,t)
      \le\frac{2}{h^2}\big[P(2h,t)-P(h,t)\big] .
       \qquad}                                                      \tag{3}
$$
这里 $m_i$ 是当前投影下场强 $h$ 的条件均值，平均后求和除体积正好为 $P_h$。这个估计允许 $tF$ 改变所有投影的联合律。

若反号条件成立，则 $P_t(h,0)=0$，$P(h,t)\ge0$，且 $P(2h,t)\le P(2h,u)$。由 (3) 积分，
$$
 P(0,u)\le P(h,u),\qquad
 P(h,u)\le P(h,0)+(u/h)^2 P(2h,u).                                  \tag{4}
$$
由[周期压强界 (2)](hamming.md#一沿被略去的轴加场)，$P(h,0)\le C(h^{1+\alpha}+1/L)$ 于 $0<h\le1$。从 $h=4u$ 起用 (4) 倍增至 $[1/2,1]$，各步系数至多 $1/16$，末端只用一致有界性。反号使 $|F|\le V$，因 $F(0)=0$。故 (1) 成立，$u\ge1/8$ 可直接放大常数。

## 二　用原格参考态居中

固定 $L$ 和 $F$，以边长 $mL$ 的大偶周期图平铺 $m^3$ 份 $F-\pi F$ 的不交平移，合计为 $B$。仍记 $P$ 为用 $B$ 的每点压强，对应体积 $V'=m^3 V$。导数限制原样成立。固定 $h>0$ 时令 $\nu_h$ 是正场平移不变态，有
$$
       \lim_{m\to\infty} P_t(h,0)
           =V^{-1}(\nu_h F-\pi F),\qquad
        |\nu_h F-\pi F|\le C V h^\alpha,\quad 0<h\le1 .             \tag{5}
$$
首式用局部极限和周期性。为证第二式，在大周期图用 (3) 的第一步和[纵向磁化率上界](../ordering/modulus.md#一正场磁化作参数)，
$$
          |P_{th}(h,0)|
             \le \sqrt{P_{tt}(h,0)P_{hh}(h,0)}
             \le \sqrt2\,P_h(h,0)/h .
$$
在两个固定正场间积分，先送 $m$ 趋于无穷，再用 $M(h)\le Ch^\alpha$ 和零场局部极限下送较小的场即可。未在有限周期上将 $h^{-1}$ 一直积分到零。

设 $A(h)=\limsup_{m\to\infty}\sup_{0\le t\le u}P(h,t)$。由凸性，$P(h,t)\ge P(h,0)+tP_t(h,0)$。因此用 (3) 及 (5) 有
$$
        A(h)\le C(h^{1+\alpha}+u h^\alpha)
                    +(u/h)^2(A(2h)+C u h^\alpha),
                      \qquad 4u\le h\le1/2 .
$$
同样倍增得 $A(0)\le A(4u)\le C u^{1+\alpha}$。此时 $|B|\le2V'$。将大周期图切成 $m^3$ 份小周期图，两份配分的每点对数各只变 $O(1/L)$，因 $B$ 保持原样。故 (2) 成立。最后一次边界比较也只需同样的每点误差。

例如任取一张自旋律 $\lambda$，对满足上述导数限制的 $F$，由熵不等式和 (2) 直接有
$$
   V^{-1}|\lambda F-\pi F|
        \le C\left(\frac1L+
                 \frac{D(\lambda\Vert\mu)}V\right)^\theta.            \tag{6}
$$
对不带导数限制的完整自旋事件，另用[整盒不等点界 (1)](hamming.md#结论)，指数会更小。
