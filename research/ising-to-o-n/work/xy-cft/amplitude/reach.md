# 将局域削弱的镜像误差推到更远的面

**研究推导，待复核。** 三维最近邻零场临界自由 XY。记 $Q_r=[-r,r]^3$，$g(r)=G(re_1)$，$a_r=r^{-3}\sum_{Q_r}G$。有限处任意削弱原图各边，所得耦合记为 $J$。用 $\mu^J_{uv}$ 表示[普通桥](../../switch/visit/ordinary.md)，总质量为 $G^J(u,v)$。若所有被改动的边的两个端点及 $u,v$ 都在 $Q_{R/8}$，则存在 $\epsilon>0$ 使
$$
 \boxed{\quad
 \mu^J_{uv}\{\gamma\not\subset Q_R\}
      \le C a_R\min\{1,(1+|u-v|)R^{-\epsilon}\}.
 \quad}                                                           \tag{1}
$$
不依赖被削弱的边数及幅度。与[单侧任意历史 (4)](../axis/return.md#把旧图翻到另一侧)相比，增加了削弱局域在小盒的条件，因而可去掉总削弱量项。

## 反射后只看没走到镜像的路径

只证正第一轴。取 $l\ge R$，令 $p(l)$ 为普通桥到达第一坐标 $l$ 的质量。将全部被改动的边关于平面 $P=\{x_1=\lfloor 7l/8\rfloor\}$ 反射，在其镜像上施加相同的削弱，记所得反射对称图为 $J'$。当 $R$ 充分大，所有新改动都在第一坐标不小于 $\lceil3l/2\rceil$ 处。于是
$$
           p(l)\le p(\lceil3l/2\rceil)
                    +\mu^{J'}_{uv}\{\gamma\cap P\ne\varnothing\}.     \tag{2}
$$
确实，跨到 $l$ 但不到 $\lceil3l/2\rceil$ 的步列经过 $P$，且没有使用新增的削弱边。对每一组逐步删除标记，进一步削弱未使用的边只会增大其路径权。这是[普通桥的配分比单调性](../../sector/fold.md#带参数的-simon-判据)，可先在两个图的同一有限盒上使用。固定步列的权重有自由极限，有限处的改动用局域密度比即可。无限图上的普通桥无质量逃出穷竭，见[短腿的统一尾](../axis/return.md#改变一条边)，故可对固定有限步列的比较再求和。

取关于 $P$ 的反射 $\vartheta$。由[触面混合界 (1)](../../embedding/association/probe-mirror.md#混合界)，再用 Ginibre 放大到全格，(2) 的末项至多为
$$
       \min\big\{G(u-\vartheta v),
          \langle z_u z_v\bar z_{\vartheta u}\bar z_{\vartheta v}
                                      \rangle^{1/2}\big\}
       \le C a_l\min\{1,(1+|u-v|)l^{-\epsilon}\}.
$$
最后一步是[近端两腿的同号估计](../axis/return.md)。具体而言用 $2G(u-v)$ 乘根号内的量，由余弦 Ginibre 以上界的形式拆成两项同点二荷、两枚远腿。在各远腿应用[全方向幂降](../drift/cone.md)，再用 $G(u-v)\gtrsim (1+|u-v|)^{-2}$。第一项直接由位置比较。

因 $p(l)\to0$，迭代 (2) 即可。用[滑动红外](../../infrared/scale.md)的 $a_l\le C(R/l)a_R$ 求和，再合并六个方向，得 (1)。
