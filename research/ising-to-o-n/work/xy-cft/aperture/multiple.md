# 一个命中小盒加入任意多枚硬端荷

**条件推导，待复核。** 三维最近邻自由 XY 在磁化率端点 $\beta_\chi$。用[非零全格距磁极限 W](../normalization.md)与[标准柱曲率界 H](../../os/vector/twist.md)。写 $\lambda_j$ 为[硬端一致指数](../smoothing/ladder.md)，$p_j$ 为[磁场极限的同号团主幂](../multiplication/exponent.md)，$\lambda_0=p_0=0$。下文只需先固定半径倍率再送格距。

## 结论

若[固定剂量检验 U](../winding/replace.md)失效，则
$$
 \boxed{\qquad
       \lambda_{j+b}\le p_j+\lambda_1+(2-\lambda_1)(b-1)^2
                     \qquad(j\ge0,\ b\ge2).
       \qquad}                                                     \tag{1}
$$
$j,b$ 都是整数。$b=2$ 时是[在根腿处留下两枚荷](../screening/charge.md)配全格磁矩的界。这里先给中性磁词的全部真实配偶，再在**每张余图**上对一枚仍可转动的硬端用双份 Ginibre。系数可依赖 $j,b$，因只在最后比较幂，这种依赖不进入 (1)。

尤其对[两离散凸共轭之差](slope.md#增量与重数)
$$
     D(\theta)=\sup_{n\ge0}(n\theta-\lambda_n)
                    -\sup_{n\ge0}(n\theta-p_n)
$$
有
$$
 \boxed{\quad
  D(\theta)\ge \sup_{b\ge2,\ b\in\mathbb Z}
        \{b\theta-\lambda_1-(2-\lambda_1)(b-1)^2\}
  \ \ge\ \frac{\theta^2}{4(2-\lambda_1)}+\theta-O(1)
                  \quad(\theta\to+\infty).
 \quad}                                                            \tag{2}
$$
第一步将 (1) 移项后对 $j$ 取上确界，第二步取最接近 $1+\theta/[2(2-\lambda_1)]$ 的整数。[硬端下凸包斜率中的额外重数](slope.md#增量与重数)因而必须无穷多。更具体地，斜率不超过 $\theta$ 的额外重数是 $D'_+(\theta)$，由凸性、$D(0)=0$ 及 (2) 至少为 $\theta/[4(2-\lambda_1)]+1-O(1/\theta)$。尚未排除这许多额外斜率。

## 选取原图和磁窗

用[一荷纪录](../screening/half.md#假定单根比较有无界损失)的原格自由删弱图，在 $Q_{12s}$ 完整，场 $h\ge0$ 支在 $Q_s$，根 $x$ 在 $Q_{12s}$ 外。$Q_s$ 指最大模格盒。沿纪录 $s\to\infty$ 取 $A(s)\to\infty$，
$$
    m=m_h(x)>0,\qquad
    m_{Q_{6s}}(x)\lesssim m,\qquad
    \sum_{i\in Q_{10s}}G(x,i)\lesssim s^3 a_s\,m/A(s).
                                                                    \tag{3}
$$
$G$ 为本图撤场点积，$a_r^2=G_\infty(0,re_1)$ 为全格零场轴值。$C_h$ 表复荷矩，振幅乘进键、场和每个读数。$\mu$ 是从 $x$ 到全部场的实际横路，质量 $m$。

固定大整数 $K$，$d=\lfloor s/K\rfloor$。用 $O(K^2)$ 座半径 $d$、中心 $c$ 距 $\partial Q_{4s}$ 至多 $2d$ 的格盒覆盖此面。取 $R=\lfloor\delta s\rfloor$，$\delta>0$ 是足够小的固定常数，可依赖 $j$。每座覆盖盒在 $c+10de_1$ 放一枚半径 $d$ 的均匀概率窗 $U$，在距该窗中心 $2R$ 的正第一轴方向放一枚半径 $\lfloor\eta R\rfloor$ 的均匀概率窗 $V$，$\eta$ 如[中介窗](../multiplication/lower.md)。置
$$
                         P=jU-jV,\qquad F=C_h(P).
$$
各次出现的窗标签均独立取样。$j=0$ 时取空表、$F=1$。对所有充分大的固定 $K$ 和随后充分大的 $s$，每座盒都有
$$
                          F\ge c_j (a_d a_R)^j K^{-p_j}.            \tag{4}
$$

为证，先按 Ginibre 撤场。全格无场同一磁矩除以 $(a_d a_R)^j$ 的极限与 $(d/R)^{p_j}$ 可比，见[全格单端主幂 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)。由[两团留盒 (1)](../twoleg/shell.md#联合响应)，本图与全格之差至多
$$
        C(s/R)^{-2\gamma} M_R(z_U^j)M_R(z_V^j),
$$
这里 $1/2<\gamma<\lambda_1$，$M_R$ 指该文尺度为 $R$、在各自中心取得的自由盒一阶预测范数，$z_U,z_V$ 表窗上复自旋平均。两座小壳可用固定几何比例，$\eta$ 预先取足够小。第二份范数至多 $C_j a_R^j$，第一份除以 $a_d^j$ 后的上极限至多 $C_j(d/R)^{p_j}$。这正是[单镜到整壳的固定倍率用法](../operator/minor.md#普通内窗与任意真外端)，亦见[两层磁腿中的 (9)](slope.md#只翻中间窗的标签)。常数不依赖固定倍率的大小。故先取 $\delta$ 充分小即可让留盒误差小于主项一半，得 (4)。图随 $s$ 变动并不影响该误差估计。

## 大多数被选小盒未被附加路访问

固定 $\epsilon>0$，取 $L=\lceil K^\epsilon\rceil$、$l=\lfloor d/L\rfloor$。每座大盒的候选小盒 $J$ 取步长 $l$、半径 $l$ 的格盒，留在 $Q_{5d}(c)$ 内，至多 $C L^3$ 座。照[首次到面后在一座大盒分层](../screening/charge.md#只在选中的大盒内分层)，每条根路按首次进 $Q_{4s}$ 的位置选一座覆盖盒，再在距 $c$ 为 $2d$ 至 $4d$ 的各层选出 $\gtrsim L$ 座自己命中的 $J$。所选中心在任一半径 $w$ 的格盒内至多 $C(1+w/l)$ 枚。

对每座覆盖盒，把 $P$ 展为带场真实配偶的未归一测度 $\rho$，总质量 $F$。既可有 $U,V$ 之间的直配，也可有从任一标签到场的路，每对异号直配给二，场配给一。读完所有配偶的余振幅记为 $p$。对该盒的某一座候选 $J$，写
$$
        H_J(p)=\mu_{xh,h}^p\{\text{命中 }J\},\qquad
        E_J=\{\text{全部附加路都避开 }16J\}.
$$
则至少有一对预定的覆盖盒和候选 $J$ 满足
$$
                \int \mathbf1_{E_J} H_J(p)\,d\rho
                             \ge c K^{-2} L^{-2} m F.              \tag{5}
$$

先给整条根路。此后的磁矩记作 $\widehat F$。由[任意带号词损失 (4)](charge.md#前缀上所有固定比例的磁矩)，
$$
       0\le\int(F-\widehat F)\,d\mu
           \le C_{j,K}a_s^{2j-1}\big[G(x,U)+G(x,V)\big]
           \le C'_{j,K}m a_s^{2j}/A(s)
$$
于 $j\ge1$。余词矩用有场复 Wick 与全正一臂，末步用 (3)。对固定 $K$ 由 (4) 可同时保留全部覆盖盒中 $\widehat F\ge F/2$ 的根路，质量至少 $m/2$。

对每条留下的根路和它所选的覆盖盒，在真实余图中读出 $\widehat F$ 的附加路。设一条附加路触及所选放大盒 $16J$ 的数目为 $N$。对每一条指定的 $U$ 或 $V$ 到场的路有
$$
               \int N^n\lesssim_n a_d \qquad(n\ge1);
$$
对指定异号直配相应上界为 $C_n a_d^2$。这里积分只计指定的一条路。确实指定的两端距所选盒至少固定倍 $d$。直配先撤场，到场的路用[共同角首次停下](../pressure/ghost.md#在共同自由点停下)。在[普通桥多目标 (1)](../report/route.md#多次访问估计)取尺度 $d$，每个普通端另给 $a_d$。展开 $N^n$ 后根目标至多 $CL$ 种，吸入 $(l/d)^{2\gamma}$，各树边的一行和由一维排列和 $2\gamma>1$ 一致有界。重复中心可先合并。若触及者达到所选数的一半，必有一条至少触及 $c_jL$ 座。指定这一条先读，余下每枚腿用 $C_j a_d$ 上盖，故此种配置的未归一质量至多
$$
                        C_{n,j} L^{-n} a_d^{2j}\le F/4 .
$$
确实 $a_d/a_R\lesssim K$，先取 $\epsilon n>p_j+j+1$，再取 $K$ 充分大即可。$j=0$ 没有附加路。

因而把每座被选小盒的回避贡献相加再除以本大盒的 $F$，每条留下的根路至少给 $c L$。按[实际时间换序](../marked/layers.md#每座盒分别改换次序)，对每一对大盒和候选小盒先读 $\rho$，再放开根路上除命中 $J$ 以外的要求。各对的 $\int\mathbf1_{E_J}H_J\,d\rho/F$ 之和至少 $cLm$。候选总数至多 $C K^2 L^3$，即得 (5)。

## 在一份余图上增加谐波次数

固定 (5) 的两座盒。以下只看 $E_J$。在 $p$ 图把 $J$ 接成一枚自由角 $o$，记接线为 $*$。置
$$
             D_n(p)=C^{p,*}_h(no-x),\qquad
             w(p)=C^{p,*}_h(o).
$$
此处 $o$ 用单位振幅，$x$ 仍带真实读数。则
$$
     D_2(p)\ge H_J(p),\qquad D_1(p)\le C K^{-\gamma}m,\qquad
                w(p)\ge c K^\gamma H_J(p)/m .                      \tag{6}
$$
首式是[缩点后反向 (3)](../screening/charge.md#在命中的小盒留下两枚正荷)。第二式先在 $\partial Q_{6s}$ 上预测 $x$，按 (3) 其模至多 $C m$，再在 $J$ 中心的固定小倍 $s$ 壳上传递 $o$ 的一荷，得 $C(l/s)^\gamma$。削弱图的硬壳谐波可由补满上盖。

为证末式，用[一枚实际场腿的命中 (1)](../report/gate.md#保留一枚真标记的估计)，
$$
             H_J(p)\le C\,\tau_p(J,h)\,m_J^p(x),
$$
其中 $\tau_p(J,h)$ 为硬 $J$ 与场 $h$ 的相对角曲率，在此几何由 H 一致上盖。$m_J^p(x)$ 只钉正 $J$，在接线图撤场时等于 $o,x$ 的点积，故也由第二式的证明上盖。由[两组相对角 (2)](../../lee/phase/angle.md#定理)，$w(p)\ge\tau_p(J,h)/(2+\tau_p(J,h))$。这给出 (6)。

给 $h$ 接一枚新的共同自由点，在零场增广图中对 $no-x$ 与一荷 $o$ 各补足共同点上的净荷。由[双份 Ginibre 乘积下界](../../infrared/charged.md#证明)，
$$
             D_{n+1}(p)D_{n-1}(p)\ \ge\ D_n(p)^2 w(p)^2 .
$$
各处 $x$ 的实际振幅次数一致。若 $H_J(p)>0$，则 $w(p)>0$，各 $D_n$ 由连通性严格正，或由上式和 $D_2>0$ 直接推出所需各项。取对数逐次求和，对 $b\ge2$ 得
$$
 \begin{aligned}
     D_b(p)&\ge D_2(p)^{b-1} D_1(p)^{-(b-2)}
                              w(p)^{(b-1)(b-2)}\\
          &\ge c_b m K^{\gamma b(b-2)}
                                     (H_J(p)/m)^{(b-1)^2}.
 \end{aligned}                                                      \tag{7}
$$
第二行在 $H_J=0$ 时也成立。**先在同一张图上升阶**，再按 $\rho/F$ 的真实概率用 Jensen，回避事件外将 $H_J$ 置零。由 (5)，
$$
   \int \mathbf1_{E_J} D_b(p)\,d\rho
       \ge c_b m F K^{\gamma b(b-2)}(K L)^{-2(b-1)^2}.             \tag{8}
$$

## 保留配偶回到初图

因为 $16J$ 未动，按[小盒接线权比 (3)](../report/route.md#在较大盒的首次入口改接终点)及[接线后再抽实际配偶 (4)](../screening/charge.md#在命中的小盒留下两枚正荷)，
$$
       \int\mathbf1_{E_J} D_b(p)\,d\rho
               \le C\, C_h^*(bo-x+jU-jV).                           \tag{9}
$$
确实给 $J$ 加锁角星形边时，附加路上的显式权不变。初图及读完附加路的余图只各出现一份场配分，二者的星形边乘子均值之比一致有界。对直配和到场的配偶都可保留全部指定后再读 $bo-x$。放开配偶限制后，异号标签之间及标签到场的收缩均非负，恰可由联合矩上盖。

在 $\partial Q_{6s}$ 先预测 $x$ 付 $C m$。再在 $c$ 周围半径 $\lfloor R/2\rfloor$ 的壳上预测 $Q_{20d}(c)$ 内的 $o$ 和 $U$，共同转角的净荷为 $b+j$。$V$ 在较大壳外。按[共同转角 (2)](../wire.md#两张角表的共同转角)及两窗各自的条件矩上界，
$$
       C_h^*(bo-x+jU-jV)
            \le C_j m(a_d a_R)^j W_{b+j}(20d,\lfloor R/2\rfloor).
                                                                    \tag{10}
$$
内侧接线不影响转角。两窗各自的固定倍邻域与 $J$ 分离，故窗上的 $2j$ 阶绝对矩分别至多 $C_j a_d^{2j}$ 和 $C_j a_R^{2j}$，如[同图换壳 (7)](charge.md#另放一圈终场)。这里 $C_j$ 可依赖 $\delta,\eta$。

合并 (4)、(8)–(10)，消去 $m(a_d a_R)^j$，令 $K$ 任意大。由硬端一致指数的定义，
$$
       \lambda_{j+b}
          \le p_j+2(1+\epsilon)(b-1)^2-\gamma b(b-2).
$$
先令 $\epsilon\downarrow0$，再令 $\gamma\uparrow\lambda_1$ 即得 (1)。这里仍只有关于 $b$ 的二次费用，不能将 $b$ 任意增大直接同 $\lambda_b/b\to\infty$ 比较。
