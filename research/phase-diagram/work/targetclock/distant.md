# 远端在盒外任意远时的真实改键窗口

研究推导，待复核。三维零场最近邻，$N=3,4$，$\beta_*$ 的偶周期极限。取[真桥小盒占时](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)的 $3/2<\rho<3$ 和合格二进半径 $s,t\le R$，即 $B(l)\le C_* b_l$ 于 $l=s,t,R$。在边长 $t$ 的盒 $E$ 内，所有点到 $x,x'$ 的距离均为 $\asymp R$，$|x-x'|\asymp s$，允许 $x=x'$，合点取 $b_s=d_s=1$。记
$$
 A=g_R,\quad a=g_t,\quad b=b_t,\quad d_l=b_l/g_l,\quad
                        \Lambda=b_R^2/d_s,\qquad m_t=t^3b .
$$
边集 $F$ 中各边至少一端在 $E$，允许跨界。对充分小的固定 $c>0$，各键**独立**改到 $|J_e-\beta_*|\le c/m_t$，其余不变。在真实改图中对全部 $i,j\in E$ 同时有
$$
 \boxed{\begin{aligned}
     K_i:= C_J(x+x'-2i)&\asymp\Lambda,\qquad
     U_{ij}:=C_J(x+x'-i-j)\lesssim\Lambda/d_t,\\
     \sum_{e\in F}|\partial_{J_e}G_J(x,x')|&\lesssim t^3\Lambda,\\
 \frac{|G_J(x,x')-G_0(x,x')|}{G_0(x,x')}
              &\lesssim \|J-\beta_*\|_\infty\,m_t
                                      \frac{b_R^2}{b_s b_t}.
 \end{aligned}}                                                     \tag{1}
$$
下标 $0$ 为初态。常数与两个宽度比独立。与[四分量三访法](window.md)相比，去掉了温差的两项比值损失，也不再要求改动可按端点拆开。该式仍只限制普通二点的变动量。

## 先保留一枚远端

使用[逐键调温](reserve.md)的 (1)，$v_e=c_0/m_t$ 符合要求，取 $\theta=3-\rho$ 和小常数 $c_0$。实际上以下一直允许该文 (1) 的任意 $v$，键范围为 $c v_e$。局部表均已有该文 (2)。写 $w=x$ 或 $x'$，在[短表](chart.md)的论证上另外要求
$$
 \begin{aligned}
          G(w,i)&\asymp A,\qquad
          C(2i-w-j)\lesssim (A/\sqrt a) B(d_i)D(d_j)
                                          \quad(i,j\in E).
 \end{aligned}                                                     \tag{2}
$$
这里 $d_i,d_j$ 为允许距离，和二荷比的距离下标按上下文区分。初态由[普通增长与远近端 (1)、(3)](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#结论)成立，因为 $D(t)\asymp\sqrt a$，$G(w,i)\asymp A$ 用合格 $R$ 的[任意方向比较](../../../ising-to-o-n/work/non-gaussianity/onset/pin.md#结论)。若距离略超过 $R$，放大固定倍率即可。$i=j$ 的上界也可直接用普通配对。

在 (2) 保持时，任意表可含恰好一枚远普通端，付 $A/\sqrt a$，局部各端按只看局部的原权。确实[逐腿递推](chart.md#由短表到长表)不在普通端加偶极，远端和任一普通近端配对可由 $A$ 支付，和另一近端接同一双荷时用 (2)。其它终项与分母不受影响。故[占时分格](reserve.md#已知短表界时的占时)逐字适用。对 $G(w,i)$ 取 $d_i=t$，权为 $O(A)$，对第二表取任意准许距离。两项的速度分别至多常数倍的对应权。用同一首次达到门槛论证，(2) 在整个小窗口内保持。常数可在初值处预留固定余量。

## 保留两枚远端的分离标记

暂假定 $K_i\lesssim\Lambda,\ U_{ij}\lesssim U_*:=\Lambda a/b$。初态由[两团四腿 (1)](../../../ising-to-o-n/work/non-gaussianity/onset/pin.md#结论)有这些上界及 $K_i$ 的下界。要在 $K_i$ 或 $U_{uv}$ 任一条桥上切开 $m=2k$ 枚标记，取位置彼此及到旧局部端至少 $l$，$1\le l\le t$。记
$$
                     S=t/l,\qquad V=B(l),\qquad b\le V\lesssim b S^\rho .
$$
则对应的交替带号表费用分别至多
$$
                      C_m\Lambda V^m S^{C_1},\qquad
                      C_m U_* V^m S^{C_1},                          \tag{3}
$$
其中 $C_1$ **不随 $m$ 增大**。以下说明在改图上的交换，仿照[奇数枚切口 (4)](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#两枚普通远端与奇数枚切口)与[两个指定远端 (6)](../../../ising-to-o-n/work/xy-cft/endpoint/two.md)。$K$ 表有原负双荷 $-2u$，$U$ 表有 $-u-v$。两表都有 $x+x'$、$k$ 个新负双荷 $-2i$ 及 $k$ 个新正双荷。

对各新负双荷点 $i$，按[选距 (2)](chart.md#由短表到长表)以 $l$ 为共同距离选同一半径 $r\le l/64$，伙伴 $p_i$ 取留在盒内的轴点。置 $H=g_r$，则
$$
        H\gtrsim D(l)^2\gtrsim a,\qquad
        r/l\gtrsim_m S^{-\rho/(\sigma-\rho)},\qquad
        H\lesssim_m a S^{C_2}.
$$
后两式因 $g_r\lesssim a(t/r)^\rho$，而 $H=(\lfloor\kappa l\rfloor/r)^\sigma D(\lfloor\kappa l\rfloor)^2$。这里 $\kappa$ 可随 $m$ 缩小，$C_2$ 只读 $\rho,\sigma$。以下 $\lesssim_*$ 表可额外损一个固定的 $S$ 幂，其指数只读 $\rho,\sigma$。凡有 $m$ 个双荷的项仍按 $l$ 的固定比例给每个 $O_m(V)$，**不**统一按 $r$ 重新给价。

和
$$
                    Q=x-u+\sum_i(p_i-i)
$$
交换。$C(Q)\gtrsim_m A H^k$，用[逐次添入短偶极 (5)](../../../ising-to-o-n/work/xy-cft/endpoint/two.md)的三角归纳。$G(x,u)\asymp A$，各短偶极至少 $H/2$，不同中心间的配对至多 $C D(l)^2$，按 (2) 的选距可令其至多 $\epsilon_m H$。各项中远腿普通配对至多 $C A$。

冻结 $x,-u$ 及各新负双荷的一枚负腿，交换 $x'$。下表为两份输出上界，按 $\lesssim_*$ 解释。用 $W_0=\Lambda$ 或 $U_*$ 分别对应 $K,U$。第一行是把剩余旧负腿一同移出，第二行是把新负双荷的剩余负腿一同移出，第三行是从 $Q$ 换回正腿。
$$
\begin{array}{c|c|c}
      &\text{第一份}&\text{第二份}\\ \hline
  \text{旧负腿}& A V^m & W_0 H^k\\
  -i& A a V^{m-1}\ (U),\quad A V^m\ (K)
                             & \Lambda H^k+U_* V H^{k-1}\\
  p_i& A a V^m\ (U),\quad A V^{m+1}\ (K)
                             & U_* H^{k-1}
\end{array}                                                         \tag{4}
$$

第一份用 (2) 后的一远端递推，局部普通腿各付 $O(\sqrt a S^{\rho/2})$，至多三根。第三行换回 $p_i$ 时，只有它和 $i$ 须将距离降为 $r$，只损一份固定幂。$U$ 表中的 $u,v$ 可以重合，因同号普通腿不缩短彼此距离。

第二份第三行以及第一行的 $U$ 情形，按[两枚同号标签共同抽取 (2)](../../../ising-to-o-n/work/xy-cft/endpoint/exchange.md#同号的两根远腿)先保留 $x,x'$ 及两个伙伴，用 $U_*$，其余普通配对各付 $O(H)$。第一行的 $K$ 情形及第二行有一处重复负腿 $-2j$，其中 $j=u$ 或 $i$。和 $x-j$ 交换 $x'$，冻结 $x,-j$。若再移出 $-j$，付 $K_j$，另一份普通配对至多 $C_m A H^k$。若移出别的负腿，付 $U_*$，另一份保留一个负双荷 $-2j$，将它与两个正伙伴一起抽取。含 $x$ 时三点至多 $\lesssim_* A V$，否则至多 $\lesssim_* a V$，余下普通配对中还有一笔 $A$。分母为 $G(x,j)\asymp A$，所以费用至多 $\lesssim_*\Lambda H^k+U_* V H^{k-1}\lesssim_*\Lambda H^k$。这里 $H$ 的 $k$ 次幂来自同一辅助半径，不将每个 $H$ 单独放大到 $a S^{C_2}$。两列相乘除以 $A H^k$ 即得 (3)。有界 $l$ 直接共同抽取 $x,x'$，其余腿由有界性控制，因 $V\gtrsim1$、$a/b\lesssim t^\rho$，同样成立。

## 真实窗口

把 (3) 代入[分格](reserve.md#已知短表界时的占时)，取 $m\theta>3+C_1$。因保留了 $V=B(l)$，在边长 $d$ 的层，分离部分至多付 $C W_0 (d/t)^{m\theta-C_1-3}$，底层同样。于是 $K_i,U_{ij}$ 在 $\sum v_e|\partial_{J_e}|$ 下的费用分别至多 $C\Lambda,C U_*$。用首次到达门槛前的积分，保持两个上界以及 $K_i$ 的下界。

对 (1) 取 $v_e=c_0/m_t$。由[真实步数界 (4)](reserve.md#从占时返回真实参数)、[到达比较 (1)](../occupation/arrival.md)及[一访时间 (5)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)，
$$
     \sum_{e\in F}|\partial_{J_e}G_J(x,x')|
                  \lesssim\sum_{i\in E}K_i\lesssim t^3\Lambda.
$$
初态 $G_0(x,x')\asymp b_s/d_s$，积分即得末行。这里既未使用磁场 Wick 性，也没有从过点严格响应推断完整热导数同号。
