# 一条弱桥上两枚时间之间的末图二点

**研究推导，待复核。** 有限零场铁磁球面图，任意固定整数 $N\ge3$，允许确定半径。各腿均带实际长度，令 $z=s^1+\mathrm i s^2$，$V(a,b)=\langle z_a\bar z_b\rangle$。取两非负窗 $W,f$，在[未归一普通桥](../traceaxis/active.md#普通链的绝对时间) $\mu_{W,f}$ 读每处的原始时间 $T_i$，末图记 $p$。对两格点 $i,j$ 记
$$
 \begin{gathered}
    G=V(i,j),\qquad C_n=\langle z_i^n\bar z_j^n\rangle,\qquad
                 B_i(j,a)=\tfrac12\langle z_i^2\bar z_j\bar z_a\rangle,\\
    D=\int T_iT_j\,d\mu_{W,f},\qquad
          D'=\int T_iT_j V_p(i,j)\,d\mu_{W,f}.
 \end{gathered}
$$
$D'$ 相当于在余图里把两枚时间再接一次。下式不需要两根外腿同窗，也不需要预知三荷二点的尺度。

## 有限图比较

若 $G>0$，则
$$
 \boxed{\quad
    D'\lesssim \frac{C_2}{G}\, D+
       \frac{C_2}{G^2}
         \big[B_i(j,W)B_j(i,f)+B_i(j,f)B_j(i,W)\big].
       \quad}                                                       \tag{1}
$$
若 $G=0$ 则 $D'=0$。在 $G>0$ 时还有不放大三荷的双侧式。写 $A_i(j,a)=\langle z_i^3\bar z_j^2\bar z_a\rangle$，则
$$
    \left|\sqrt{\tfrac92 C_2 D'}-\sqrt{C_3 D}\right|
       \le\tfrac12\sum_{(h,k)=(W,f),(f,W)}
                         \sqrt{A_i(j,h)A_j(i,k)} .                  \tag{2}
$$

取 $X=z_i,Y=\bar z_j$，另取同一零方向的 $U_a=s^1_a+\mathrm i s^3_a$。按[两根外腿的四标签比较](../blocktilt/diamond.md#四个标签的平方根)，以 $H=X^2Y^2$ 为背景，在其余四枚标签 $X,Y,U_W,U_f$ 使用该式。两枚 $U$ 可取不同的非负窗，因其论证给每个标签一枚独立正系数，所有偶项仍非负。按实色配对，两个 $U$ 互不相接，$U$ 接 $X$ 或 $Y$ 的颜色收缩均为 $1/2$。故
$$
   \langle H U_W U_f\rangle=D,\qquad
   \langle H X Y U_W U_f\rangle=\tfrac92 D'.
$$
确实 $n$ 枚 $X$ 和 $n$ 枚 $Y$ 时，给定 $U_W$ 所接的一边有 $n^2(n-1)!$ 份配法，各乘 $1/4$。两种选择分别给按相反次序切开的两枚时间。$n=3$ 时多的一条 $ij$ 边在末图读。$i=j$ 仍用两份有编号的切口。又 $\langle H X U_a\rangle=A_i(j,a)/2$，同理交换 $i,j$。代回得 (2)。

由[一侧荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)的实稳定逼近，
$$
                F(u,v)=\langle e^{z_i+u\bar z_j+v\bar z_a}\rangle
$$
在零处满足 $F_u F_{uuv}\le F_{uu} F_{uv}$，即在 $F_u$ 上再次用 Rayleigh。各导数按荷数配平，给出
$$
     G\,A_i(j,a)\le 3 C_2 B_i(j,a),
                          \qquad G C_3\le \tfrac32 C_2^2 .
$$
后者也可直接取 $a=j$。代入 (2) 得到 (1)。

## 旧路后的一根弱桥

采用[旧桥后的合格图](../frame/restart.md#结论)的三维零场最近邻三、四分量球面、偶周期磁化率端点的原温度周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录和向外条件。在该页的有效尺度极限先选定合格图 $q$，在其上取 $V_q(W,f)=1$，$W$ 任意非负，普通体窗 $f$ 含 $s^{-3}/\sqrt{g_s}$ 的磁单位。取 $m=s^3 b_s$，令
$$
           e_s=b_s/\sqrt{g_s},\qquad m_i=\int T_i\,d\mu^q_{W,f}.
$$
在 $\{f>0\}$ 的固定内紧盒 $K$ 中，$i,j$ 第一坐标相隔至少 $\delta s$，$\delta>0$ 固定。则
$$
 \boxed{\quad
         e_s^{-2}D'\ \lesssim_{\delta,K}\
                       D+b_s(m_i+m_j) .
      \quad}                                                        \tag{3}
$$
特别地，对这些点对求和并除以 $m^2$，左端有界。没有要求 $b_s/g_s$ 有正底。

确实由[分离角词](../frame/chamber.md#结论)，$G\asymp g_s$，$C_2\lesssim b_s^2$，$B_i(j,f)\lesssim b_s\sqrt{g_s}$，$B_i(f,f)\gtrsim b_s$。弱腿用[一访的相对方向](../traceaxis/active.md#只需二荷探针的相对方向)，
$$
       B_i(j,W)\le2 B_i(f,W)B_i(j,f)/B_i(f,f)
                            \lesssim \sqrt{g_s}\,m_i .
$$
交换 $i,j$ 后同样成立，代入 (1) 即得 (3)。求和后的结论由[弱桥的时间矩](../frame/restart.md#多添普通桥)得到。

令 $t$ 为除以 $m$ 的实际时间，$I_t$ 为原始格点位置。取 $p_t$ 为扣到 $t$ 时的图，$h_t=V_{p_t}(I_t,f)$。还有
$$
   \int d\mu^q_{W,f}\int_{I_t/s\in K}\frac{e_s}{h_t}\,dt\lesssim_K1 .
                                                                    \tag{4}
$$
因为从 $I_t=i$ 的一刀向后完成桥，质量为 $h_t$，约去即只余 $m^{-1}e_s\sum_{i/s\in K} V_q(W,i)$，用 $f$ 的下界。故在两枚实际时间的联合律上，若位置有上述间隙，则
$$
                   \frac{V_p(I_t,I_u)}{h_t h_u}
$$
对格距紧。确实任一 $h$ 过小的部分由 (4) 和紧盒总时间高矩截断，余下用 (3)。这里分子是**整条弱桥读完后**的核，分母在相应的真实前缀上读取。未证明在两刀之间还没有走完的图上该比值也紧。
