# 两个真实热响应之差与同号两团

研究推导，待复核。有限零场铁磁单位球面，固定整数 $N\ge2$，$z=s^1+\mathrm i s^2$，$G(x,y)=\langle z_x\bar z_y\rangle$。保持一端 $x$，移动另一端。与逐项估计两个导数相比，抵消项允许保留同号两团的真四点。以下各式中的导数都改变全分量的无向键。

## 有号终点窗

取 $e=ij$，$w=\delta_i+\delta_j$，$g=G(x,w)>0$，$m=\langle|s_w|^2\rangle$。在 $G(x,y)>0$ 的点上记
$$
 D_e(y)=\partial_{J_e}\log G(x,y),\qquad
 V(y)=\frac{G(w,y)}{G(x,y)},\qquad
 K(y,y')=\frac{\langle z_x z_w\bar z_y\bar z_{y'}\rangle}
                       {G(x,y)G(x,y')}.
$$
任意实表 $p$ 满足 $\sum p_y=0$ 时有
$$
 \boxed{\qquad
    \left|\sum_y p_y(2D_e(y)-g V(y))\right|^2
             \le -2gm\sum_{y,y'}p_y p_{y'} K(y,y') .
    \qquad}                                                        \tag{1}
$$
确实在[双窗改键式 (6)](../doubling/twin.md#一条真实边)取 $u=\delta_x$ 与 $f_y=p_y/G(x,y)$，右侧中两普通腿之积因 $G(x,f)=0$ 精确消失。这里 $f$ 只在求导点选取，不随导数改变。于是 $K$ 在零和子空间上半负定，且
$$
 \boxed{\qquad
    |D_e(y)-D_e(y')|
       \le \sqrt{gm K(y,y')}
           +\frac g2\{\sqrt{V(y)}+\sqrt{V(y')}\}\sqrt{K(y,y')}.
    \qquad}                                                        \tag{2}
$$
先取 $p=\delta_y-\delta_{y'}$，用 $K(y,y),K(y',y')\ge0$。为估计余下的确定项，对每个 $k=i,j$ 用[四标签三角 (1)](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)，得
$$
 \left|\sqrt{\frac{G(k,y)}{G(x,y)}}-
        \sqrt{\frac{G(k,y')}{G(x,y')}}\right|^2
      \le \frac{\langle z_x z_k\bar z_y\bar z_{y'}\rangle}
                    {G(x,y)G(x,y')} .
$$
两项相加，以二范数的反三角得 $|\sqrt{V(y)}-\sqrt{V(y')}|\le\sqrt{K(y,y')}$，即 (2)。

## 三个格距

取三维最近邻、任意固定有限 $N\ge3$、$\beta_*$ 的周期极限。沿用[同号两团 (1)](../../../ising-to-o-n/work/non-gaussianity/onset/pin.md#结论)中 $3/2<\rho<3$、合格二进半径 $r,s\le R$ 和 $g_l,b_l$，在合格半径记 $d_l=b_l/g_l$，与该处定义相差有界倍数。设
$$
    |x-i|,|x-j|\lesssim r,\qquad |y-y'|\lesssim s,\qquad
        |u-v|\asymp R\quad(u=x,i,j,\ v=y,y').
$$
若另有 $|x-i|,|x-j|\asymp r$，则
$$
 \boxed{\qquad
        \left|\partial_{J_e}\log \frac{G(x,y)}{G(x,y')}\right|
            \lesssim \sqrt{g_r}\,\frac{d_R}{\sqrt{d_r d_s}} .
    \qquad}                                                        \tag{3}
$$
允许任一团宽度为有界格距，对应的 $g_l,d_l$ 当一。这里给定几何后还可在**任意有限组键**上把真实耦合改在固定正紧集内且 $\sum |J_e-\beta_*|\le M$，(3) 的常数再依赖 $M$。对仅在符合所列位置条件的边上作进一步改动，沿线仍满足此总预算时，端点比值的对数变化量至多为右端乘这批边的改动绝对值之和。

确实，在初态有 $g\lesssim g_r$、$V(y),V(y')\lesssim1$。同号两团给
$$
                 K(y,y')\lesssim b_R^2/(d_r d_s g_R^2).
$$
宽度有界时可用固定的小合格尺度作宽度上界。对总预算内的改动，任一固定长度的平衡表 $P$ 有
$$
           |\partial_{J_e}\log C(P)|\le C_{|P|}.
$$
这是因为对角腿的正负指定配对作正和，乘 $J_e$ 后的导数是带源与真空的该边平均副本数之差。两者由[指定配对的单边重数 (1)](../../../ising-to-o-n/work/non-gaussianity/reconnect/edgecount.md#结论)一致有界。沿线积分即保留以上三个比较，代入 (2) 得 (3)。均可先在有限图作比较，再用有限个局部因子重权传到周期极限。

特别地 $r=R$、$y\sim y'$ 时 (3) 给 $O(\sqrt{b_R})$，直接在两个终点单独用双窗式只得 $O(\sqrt{g_R})$。在改图上此特例也仅需三处普通二点上界、两分母下界及 $C(x+k-y-y')\lesssim g_R b_R$（$k=i,j$）。若只掌握[短表界](chart.md#由短表到长表)，最后一式可把 $y'$ 移回 $y$ 后使用。具体在配对展开中把该外腿沿 $yy'$ 添一步，得到原位置的外腿。沿新副本逆推时至多按该边重数选一步，插入处多一次接合所付的分母由两端的总入射重数加固定常数控制。各重数的一致矩由上述单边重数式给出。等价地可在移动前的图中先限两点入射总重数不超过固定大常数，所保留质量至少一半，添一枚最后编号的边副本即可，此时逆推唯一，正紧键强使费用有固定正下界。此处只需固定标签数。

(1) 到 (3) 不要求磁场 Wick 性。它们控制不同终点的比值，尚未控制两终点共同的标量变化。在 $r=R$、$s$ 有界时，即使只算比值，逐键相加还比 $1/\sqrt{(R^3 b_R)(R^3 g_R)}$ 窗口所需的逐键界多 $1/\sqrt{g_R}$。
