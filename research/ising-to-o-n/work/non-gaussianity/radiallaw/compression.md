# 混合三荷对普通腿的系数支配自身远镜范数

**研究推导，待复核。** 用[三档公式](nested.md#结论)的全部假设，特别是固定有限 $N\ge3$、偶周期磁化率端点、W、$r\ll t$ 为二进可积牛顿纪录及 $t g_t/(r g_r)\to1$。本页额外选一次近窗形状，以使用[同一母窗的余核消失](choose.md#同侧的两个正量)。始终允许 $x_t=c_t/c_r$ 本身趋零。

取光滑紧支、非负、立方对称的两张概率母窗 $f,g$，令 $p_r=f_r*g_r^{\rm win}$，右边为两份相应格点概率的卷积。可取 $f$ 支在原点极小球，$g$ 支在 $(2,3)^3$ 内紧集的八个正负像中，使卷积仍支在这八个卦限的相应开盒内。需要[混合三荷的三次幂上界](mixedthird.md#结论)时，对每组支撑用固定光滑包络再作空间坐标反向即可。$h_i$ 的径向约定仍同[三档公式](nested.md)，反射面 $\Sigma$ 取第一坐标 $t/2$。记 $U=z_0/\sqrt{g_t}$，$P=z_{p_r}/\sqrt{g_t}$，$M=U^2P/(c_r x_t^2)$。

## 结论

存在一致有界的非负系数 $\beta_t$ 使
$$
     \boxed{\quad
       \left\|\frac{UP}{x_t}-\beta_t\frac{U^2}{c_t}\right\|_\Sigma\to0,
       \qquad
       6q_t^2+o(1)\le\|M\|_\Sigma^2
                         \le C q_t+o(1) .
        \quad}                                                      \tag{1}
$$
其中 $q_t=H_{tt}$ 见[普通反端投影 (3)](moving.md#结论)。特别是若 $q_t\to0$，混合三荷在此单位的远镜预测本身趋零。

对 $i<t$，令
$$
              Z_i=U^2 P\,\sqrt{g_t}\bar z_{h_i}.
$$
取任意使 $q_t$ 有极限的子列，则
$$
       \boxed{\quad
        \limsup\left\|
                  \frac{Z_i}{c_t x_i}
                        -3H_{it}\frac{U^2}{c_t}
                       \right\|_\Sigma^2
                   \lesssim (\lim q_t)^{1/2}.
             \quad}                                                \tag{2}
$$
即使 $q_t\not\to0$，若 $x_t/x_i\to0$ 也只有上述估计，未由此定出 $H_{it}$。

## 一枚真点加一枚小窗

以 $F=z_{f_r}/\sqrt{g_t}$，$B=z_{g_r^{\rm win}}/\sqrt{g_t}$。对 $F^2,B^2$ 及 $((F+B)/2)^2$ 分别用[两枚缩窗公式](space.md#结论)、[余核消失](choose.md#同侧的两个正量)及[一枚缩窗的真点测试](contract.md#结论)。在任意同时取到三份系数的子列上，若 $A$ 是这三种普通腿中的任一张，$b_A$ 是其系数，则
$$
 \frac{\|A^2\|_\Sigma^2}{x_t^2}\to2b_A^2,\qquad
       \frac{\langle A^2,U^2\rangle_\Sigma}{x_t c_t}
                                          \to2 b_A .
$$
由于 $\|U^2\|_\Sigma^2=2c_t^2$，极化得
$$
              \left\|\frac{FB}{x_t}
                    -\beta_t\,\frac{U^2}{c_t}\right\|_\Sigma\to0 ,
               \qquad
      \beta_t=\frac{\langle FB,U^2\rangle_\Sigma}{2 x_t c_t}.
$$

$UP$ 和 $FB$ 之差是一批同号点对的小平移差的平均。事实上取 $l,m$ 分别按 $f_r,g_r^{\rm win}$，$FB$ 用 $l,m$，$UP$ 用 $0,m-l$，由对称性有相应格点权。对整对同移 $O(r)$，由[空带微分](../../continuity/prediction.md#跨空带的微分)和两枚同号点在近面上的普通 Wick 界，反射平方的差至多 $C r/t$，同样适用于交叉项。因此 $\|UP-FB\|_\Sigma^2=O(r/t)=o(x_t^2)$，最后一步见[同号近腿](moving.md#一枚同号近腿)。这证明 (1) 首式。若对 $r,t$ 已有[双弱秩一](finite.md#结论)，$\beta_t$ 的极限就是 $b(r,t)$。

## 三枚同号腿

用 $W$ 指原点附近半径 $t/10$ 的光滑径向概率窗对应的 $z$ 腿，仍除以 $\sqrt{g_t}$。撇号表示关于 $\Sigma$ 的位置反射。因 $W^3$ 的反射平方趋于 $6$，而
$\langle M\overline{W'}^{\,3}\rangle=6 q_t+o(1)$，由反射 Cauchy 即得下界。这里分别用普通磁窗 Wick 极限和[三枚普通反腿 (3)](moving.md#结论)，径向平均保留中心势。

用 $V$ 指与原点、镜面都有固定正间隙的同侧光滑概率磁腿，也除以 $\sqrt{g_t}$，令 $p_0>0$ 为其到原点的牛顿势。记 $D=U^2/c_t,\ E=UP/x_t$。在 $U^2\bar U'$ 背景上加四标签 $P,\bar U',\bar P',\bar V$，按[四个自由标签 (4)](reflection.md#四个自由标签)的同一交换，各项除以相同单位，得
$$
 \begin{aligned}
  \langle D\bar U'\bar V\rangle\,\|M\|_\Sigma^2
     \le{}& 2\|D\|_\Sigma^2\,\langle M\bar V\overline{E'}\rangle\\
           &+2\langle D,E\rangle_\Sigma\,
                         \langle M\bar V\overline{D'}\rangle.
 \end{aligned}
$$
由[加一枚反端的上界](moving.md#结论)，$\|M\bar V\|_\Sigma\lesssim1$。右边可以依次将 $E$ 换成 $\beta_t D$，$D$ 换成 $W^2$，误差为 $o(1)$。第二个替换按[真二荷径向替换](point.md#在外尺度换成径向球平均)。左边首项趋于 $2p_0$，右边的 $\langle M\bar V\overline{W'}^{\,2}\rangle$ 为 $6 p_0 q_t+o(1)$。所以
$$
                         \|M\|_\Sigma^2\le 24\beta_t q_t+o(1).
$$
这就补全 (1)。

## 添一枚近反腿的方向

记 $N_i=Z_i/(c_t x_i)$。由[净二荷的反射界](nested.md#净二荷的反射界)及[真外点公式 (2)](nested.md#结论)，
$$
   \|N_i\|_\Sigma\lesssim1,\qquad
   \langle N_i,D\rangle_\Sigma=6 H_{it}+o(1).
$$
在 $U^2\overline{U'}^{\,2}$ 的背景上加 $P,\sqrt{g_t}\bar z_{h_i}$ 及二者反射。按[同一交换](nested.md#净二荷的反射界)，
$$
       0\le\|D\|_\Sigma\|N_i\|_\Sigma-\langle N_i,D\rangle_\Sigma
          \le\frac{x_t}{c_t x_i}\|M\|_\Sigma
                    \|U^2\sqrt{g_t}\bar z_{h_i}\|_\Sigma
          \lesssim\|M\|_\Sigma .
$$
最后一项用该页 (5) 及 $x_t c_i=c_t x_i$。两项平方之差因而也是 $O(\|M\|_\Sigma)$。再除以 $\|D\|_\Sigma^2=2$，得到 (2)。
